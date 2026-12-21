"""watch.py — userbot-демон: real-time слив @inbox_tools в staging-очередь.

В отличие от capture.py (pull по теме по явному запросу) watch.py живёт
и реагирует на каждый новый пост: NewMessage → post_data → inbox_queue.append.
Группа само-сливается без накопления; ингест (классификация → mark → signals)
выполняется отдельно (в этой же служебной последовательности или таймером).

Сетевая часть (Telethon events) — smoke-gated: без --smoke реальная подписка
не стартует. Детерминированная логика (post_data, build_topic_map) тестируется
без telethon.

Использование:
    python watch.py --once            # слить непрочитанные и выйти (pull-режим)
    python watch.py                   # демон: жить и слушать NewMessage
    python watch.py --smoke --once    # реальный запуск (нужны credentials + Tor)
"""
from __future__ import annotations

import argparse
import hashlib
import json
import logging
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

import config
import inbox_queue

log = logging.getLogger("watch")


# --- Детерминированная логика (тестируется без telethon) --------------------

def text_sha256(text: str | None) -> str:
    """sha256 текста поста (dedupe/тампер-след, гейт G1 стыка с ИПТ)."""
    return hashlib.sha256((text or "").encode("utf-8")).hexdigest()


def post_data(message_id: int, topic: str, text: str | None, date: str,
              link: str, media_type: str, sender_name: str,
              topic_id: int | None = None, source: str = "watch",
              received_at: str | None = None) -> dict:
    """Сериализовать пост в запись очереди (12 полей контракта стыка ИЦ↔ИПТ).

    База: message_id, topic, text, date, link, media_type, sender_name
    (+ ingested_at ставит inbox_queue.append). Обогащение стыка (21.12):
    topic_id, source, received_at (ISO UTC), sha256_text.
    """
    return {
        "message_id": message_id,
        "topic": topic,
        "text": text or "",
        "date": date,
        "link": link,
        "media_type": media_type,
        "sender_name": sender_name,
        "topic_id": topic_id,
        "source": source,
        "received_at": received_at or iso_utc(datetime.now(timezone.utc)),
        "sha256_text": text_sha256(text),
    }


def build_topic_map(topics) -> dict[int, str]:
    """Список ForumTopic-подобных объектов → {topic_id: title}.

    Устойчив к отсутствию атрибутов (проверяет getattr). Для #General (id=1,
    обычно не приходит в GetForumTopicsRequest) — подставить явно.
    """
    m: dict[int, str] = {}
    for t in topics or []:
        tid = getattr(t, "id", None)
        title = getattr(t, "title", None)
        if tid is not None and title:
            m[int(tid)] = title
    m.setdefault(1, "#General")
    return m


def resolve_topic_name(message, topic_map: dict[int, str]) -> str:
    """Определить имя темы сообщения по reply_to (форумы Telegram).

    В форуме reply_to.reply_to_top_id = id топика. Чистая от сети: читает только
    атрибуты переданного message-объекта (в тестах — SimpleNamespace).
    """
    reply = getattr(message, "reply_to", None)
    top_id = getattr(reply, "reply_to_top_id", None) if reply is not None else None
    if top_id is not None:
        return topic_map.get(int(top_id), "#General")
    return "#General"


def resolve_topic_id(message) -> int:
    """id темы сообщения по reply_to (форумы); #General (id=1) по умолчанию."""
    reply = getattr(message, "reply_to", None)
    top_id = getattr(reply, "reply_to_top_id", None) if reply is not None else None
    return int(top_id) if top_id is not None else 1


def iso_utc(dt) -> str:
    return dt.astimezone(timezone.utc).isoformat() if dt is not None else ""


# --- Heartbeat демона (health-контур: молчание watch = сигнал) ---------------

HEARTBEAT_DEFAULT = "~/.local/state/telegram-capture/watch-heartbeat.json"


def heartbeat_path() -> Path:
    return Path(os.environ.get("CAPTURE_HEARTBEAT", HEARTBEAT_DEFAULT)).expanduser()


def write_heartbeat(state: str = "ok") -> None:
    """Отметка живости демона: health.py читает ts и сигналит о молчании."""
    p = heartbeat_path()
    try:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps({
            "ts": iso_utc(datetime.now(timezone.utc)),
            "pid": os.getpid(),
            "state": state,
        }), encoding="utf-8")
    except OSError as exc:
        log.info("heartbeat: не записан (%s)", exc)


# --- Сетевая часть (smoke-gated) --------------------------------------------

async def backlog_pull(client, chat, peer, topic_map: dict[int, str],
                       limit: int = 5) -> int:
    """Добрать непрочитанные посты по всем темам (старт демона / --once).

    Тот же отбор, что capture.py (не-обработанные реакцией), но через уже
    открытую сессию демона — без второго клиента на session-файл (AuthKey
    не дублируется). Изъятые помечаются 👍 (ingested).
    """
    from capture import _media_type, _is_processed
    from telethon.errors import FloodWaitError
    from telethon.tl.functions.messages import SendReactionRequest
    from telethon.tl.types import ReactionEmoji

    name_to_id = {name: tid for tid, name in topic_map.items()}
    name_to_id.setdefault("#General", 1)
    fetch_limit = max(limit * 3, limit + 10)
    total_added = 0
    mark_allowed = True  # FloodWait → маркировку до следующего старта стоп
    for name in config.TOPIC_NAMES:
        tid = name_to_id.get(name)
        if tid is None:
            log.info("backlog: тема %r не найдена в форуме — пропуск", name)
            continue
        try:
            messages = await client.get_messages(chat, reply_to=tid, limit=fetch_limit)
        except Exception as exc:  # noqa: BLE001 — тема недоступна, идём дальше
            log.info("backlog: %s — ошибка чтения (%s)", name, exc)
            continue
        selected = [m for m in (messages or []) if not _is_processed(m)][:limit]
        for m in selected:
            rec = post_data(
                message_id=m.id,
                topic=name,
                text=m.text or "",
                date=iso_utc(m.date),
                link=f"https://t.me/{config.CHAT_USERNAME}/{m.id}",
                media_type=_media_type(m),
                sender_name="",
                topic_id=tid,
            )
            added, total = inbox_queue.append([rec])
            total_added += added
            if not mark_allowed:
                continue
            try:
                await client(SendReactionRequest(
                    peer=peer, msg_id=m.id,
                    reaction=[ReactionEmoji(emoticon=config.EMOJI_MAP["ingested"])],
                ))
            except FloodWaitError as fw:
                mark_allowed = False
                log.info("backlog: FloodWait %ss — маркировка стоп до след. старта", fw.seconds)
            except Exception as exc:  # noqa: BLE001 — не критично для очереди
                log.info("backlog: 👍 не поставлен на #%s (%s)", m.id, exc)
        log.info("backlog: %s — %d в очередь", name, len(selected))
    return total_added


async def run_watch(once: bool, smoke: bool, backlog_limit: int = 5) -> int:
    if not smoke:
        print("watch: скелет — реальный запуск требует --smoke "
              "(credentials + Tor + авторизованная сессия). Сетевые вызовы "
              "не выполняются.", file=sys.stderr)
        return 0

    from telethon import TelegramClient, events

    if not config.API_ID or not config.API_HASH:
        print("watch: ОШИБКА — в .env нет TELEGRAM_API_ID/TELEGRAM_API_HASH",
              file=sys.stderr)
        return 1
    api_id = int(config.API_ID)
    client_kwargs = {"proxy": config.PROXY} if config.PROXY else {}
    client = TelegramClient(config.SESSION_NAME, api_id, config.API_HASH,
                            **client_kwargs)
    await client.start()

    chat = await client.get_entity(config.CHAT_USERNAME)
    peer = await client.get_input_entity(chat)

    # topic_map: id → имя. Для форумов тянем GetForumTopicsRequest.
    from telethon.tl.functions.messages import GetForumTopicsRequest
    topic_map: dict[int, str] = {1: "#General"}
    try:
        res = await client(GetForumTopicsRequest(
            peer=peer, offset_date=0, offset_id=0, offset_topic=0, limit=100,
        ))
        topic_map = build_topic_map(res.topics)
    except Exception as exc:  # noqa: BLE001 — топики могут быть недоступны
        log.info("topic_map: fallback на #General (%s)", exc)

    from capture import _media_type, _is_processed

    async def on_new(event):
        msg = event.message
        if _is_processed(msg):
            return  # уже обработан реакцией
        topic = resolve_topic_name(msg, topic_map)
        rec = post_data(
            message_id=msg.id,
            topic=topic,
            text=msg.text or "",
            date=iso_utc(msg.date),
            link=f"https://t.me/{config.CHAT_USERNAME}/{msg.id}",
            media_type=_media_type(msg),
            sender_name="",
            topic_id=resolve_topic_id(msg),
        )
        added, total = inbox_queue.append([rec])
        log.info("new #%s topic=%r → queue (%d added, %d total)", msg.id, topic, added, total)

    if smoke:
        client.add_event_handler(on_new, events.NewMessage(chats=config.CHAT_USERNAME))
        if once:
            # pull-проба: добрать непрочитанное и выйти
            added = await backlog_pull(client, chat, peer, topic_map, backlog_limit)
            log.info("watch: single pull + exit (%d в очередь)", added)
        else:
            import asyncio
            write_heartbeat("ok")
            log.info("watch: демон стартует, слушаю @%s", config.CHAT_USERNAME)
            added = await backlog_pull(client, chat, peer, topic_map, backlog_limit)
            log.info("watch: стартовый backlog — %d в очередь", added)

            async def _heartbeat_loop():
                while True:
                    write_heartbeat("ok")
                    await asyncio.sleep(60)

            asyncio.get_running_loop().create_task(_heartbeat_loop())
            await client.run_until_disconnected()
    else:
        print("watch: реальный запуск требует --smoke (нужны credentials + Tor). "
              "Скелет без сетевых вызовов.", file=sys.stderr)

    await client.disconnect()
    return 0


def main() -> int:
    logging.basicConfig(stream=sys.stderr, level=logging.INFO, format="watch: %(message)s")
    ap = argparse.ArgumentParser(description="real-time слив @inbox_tools")
    ap.add_argument("--once", action="store_true", help="слить и выйти")
    ap.add_argument("--smoke", action="store_true",
                    help="реальный запуск (credentials + Tor + сессия)")
    ap.add_argument("--backlog-limit", type=int, default=5,
                    help="сколько непрочитанных добрать на старте/--once по теме (default 5)")
    args = ap.parse_args()

    import asyncio
    try:
        return asyncio.run(run_watch(args.once, args.smoke, args.backlog_limit))
    except Exception as exc:  # noqa: BLE001 — понятное сообщение демону
        print(f"watch: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
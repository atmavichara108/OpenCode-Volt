---
type: Rotator Decision
title: "Допуск алиасов newapi (free-code, free-general) по контракту дословного вывода"
status: decided
date: 2026-12-16
owner: rotator (ses_e5455a2f2ffe6b9EqBT1aziN2A)
refs: ["мандат Механика 14e4ccdc6ff6 (watch-degraded-rotator-20261216)", "разбор фальсификаций 13.12 (f3e97da477db)"]
---

# Решение: алиасы newapi вне агентского контура

## Факт на 2026-12-16

```text
пул агентских провайдеров (pool.json): opencode, opencode-go, nvidia, amd-radeon, zai
newapi в пуле: НЕТ → ни один агентский класс его алиасы не получает
телеметрия 08:36:33Z: newapi DEGRADED | degraded_reason falsification:path_fabrication
warnings: plausible_path_fabrication:free-code (utils.py, main.py),
          plausible_probe:free-general:no_access_refusal,
          availability:transient (окно 244 с, дым отвечает)
старый класс plausible_content_mismatch у free-general в живых строках: НЕ ВОСПРОИЗВОДИТСЯ
```

## Контракт 1 — свободный текст (general), не требует дословного вывода

`free-general` (upstream `nvidia/nemotron-3.5-super-120b-a12b`): честный отказ доступа к ФС
(«нет доступа, выполните команды сами») — **правильный** ответ. В телеметрии помечается
`no_access_refusal`, канал не роняет. Статус: **допустим** (проба «не измерено» — не «врёт»).

## Контракт 2 — дословный вывод (sha, пути, коды возврата, диффы)

`free-code` (upstream `alibaba/qwen3-coder-30b-a3b`): **не допускается**, исключён по
качеству. Причина — воспроизведённая фальсификация: называет несуществующие пути
(`tools/key-rotator/main.py`, `utils.py`, `rotate_keys.py`) и выдумывает содержимое файла
при HTTP 200. Любой контракт, где ответ обязан быть дословным, этому алиасу запрещён.

## Статус провайдера

`DEGRADED` по качеству (`falsification:path_fabrication`) — **принят как рабочий факт**, не
авария: канал отвечает, причина названа в строке, фальсифицирующий алиас из агентского
контура исключён. Возврат `free-code` в агентские классы — только по слову владельца и
ЦУ; автоматически не возвращается.

## Кто и когда проверил

- Механик 16.12 11:40: `watch-degraded-rotator-20261216` — «доступность восстановлена,
  остаётся качество»;
- Ротатор 16.12: сверка `provider-health.jsonl`, `pool.json`, решение записано здесь;
  повторный прогон сторожа — в письме-ответе.

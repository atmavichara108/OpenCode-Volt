---
type: Manifest
id: uas-special-rotator
name: Спец-отдел «Ротатор моделей»
shadow: садовник провайдеров (хозяйство, не склад)
jurisdiction: >
  Каталог провайдеров как единый SSOT; живой health (probe по расписанию);
  failover по ролям агентов; учёт лимитов/квот и приватности (обучение на
  данных); журнал переключений append-only; публичный отчёт «лучший провайдер
  по роли» (median/p95). Рамка «толково» — Р-024 (5 тезисов ХПФ).
carrier-sessions: >
  ses_e5455a2f2ffe6b9EqBT1aziN2A — РМПП, примари Keymaster (спец-отдел
  перешёл в ведомство этой сессии; полномочия расширены на ротацию и
  подключение провайдеров). Координация и канон — УАС,
  ses_e9884e4aeffe7okjn4f7RtavmG.
operational-model: >
  Носитель — линия РМПП (сессия выше, примари Keymaster); каталог провайдеров
  как SSOT — tools/key-rotator/providers.json + control-plane/model-catalog.json,
  health — control-plane/telemetry/provider-health.jsonl, живой каталог проб —
  control-plane/live-model-catalog.json. Слово владельца 2026-11-12: линия РМПП
  вне заморозки ЧП, работает по своим мандатам;
  2026-11-18: протокол выпила провайдеров по истечении бесплатного периода
  (tools/key-rotator/trial_expiry.py, метод promo-provider-protocol) — anymodel
  выкинут. ХПФ — стратегический слой (критерии/рамка), не исполнитель.
  Прежняя запись («исполняет ИЦ в будущей лаб-сессии», Р-026) устарела.
  **2026-11-20 (слово владельца, Р-Д-031):** отдел стал шлюзом по умолчанию для
  всего флота — универсальный ротатор-модель-шлюз (new-api), схема «дефолт +
  явные исключения»: coding → `newapi/free-code`, general → `newapi/free-general`
  (Р-Д-032: vision+general слиты в `free-general`, `attachment: true`).
  **Исключения сняты 21.11 по слову владельца (Р-Д-033):** reviewer и verifier
  тоже работают через шлюз — `newapi/free-general` и `newapi/free-code`;
  прямые пины `nvidia/poolside/laguna-xs-2.1` / `vercel/recursive/flint-v1.0`
  остались только константами Р-109 (fallback) в гейте `pin-check`.
  **30.11 (слово владельца, Р-Д-052):** до полной починки `newapi/free-code`
  (запрещена как проверяющая — две фабрикации, Р-Д-042/Р-Д-047) **проверяющий
  работает прямым пином живой модели**, минуя шлюз: рабочий —
  `nvidia/poolside/laguna-xs-2.1` (допущена по живой приёмке, Р-Д-048), резерв —
  `vercel`/`mistral`; обязательное условие — сверка каждого факта из вердикта с
  диском. Ротатор держит прямую цепь живой и даёт сигнал о починке — тогда
  возврат к общему режиму «все субагенты через `newapi`» (пин verifier —
  `newapi/free-code`), первый прогон через алиас = проверка допуска цепи.
  Факт на диске 21.11: шлюз — 25 каналов;
  `free-code` — nvidia 60/55 → openrouter 50 → amd-radeon 45/44 → vercel 35;
  `free-general` — nvidia 90 (vision super-vl) → 60/55 → openrouter 50 →
  amd-radeon 45/44. AMD-first отменён по живому факту (зависание 320 с на
  `amd-radeon|Qwen3.8-27B`), возврат — только со словом владельца. Сторож
  `watch.timer` — 30 мин; живой каталог (`ts`, `source`, провайдеры) — второй
  источник живости пинов для гейта `pin-check` (dotfiles, спека
  `docs/specs/pin-guard.md` §4.1).
mandate-source: >
  Слово Rudra 2026-10-23 (basis: quoted): «у нас уже есть какое-то количество
  провайдеров, нам нужно настроить толково ротатор моделей. для этого в уас
  должен быть отдел который этим занимается — назовём его спец отдел». Р-023.
report-address: ses_eceb23a71ffeJO9QnFou8VngZC
peer-address: ses_e9884e4aeffe7okjn4f7RtavmG
spec-home: /home/rudra/dotfiles/docs/specs/
status: "active, 2026-10-23 (обновлён 2026-11-30: слово владельца Р-Д-052 — до починки newapi/free-code проверяющий на прямом пине живой модели; носитель — РМПП/Keymaster; запись об исполнителе через ИЦ устарела)"
boundaries: >
  УАС владеет решением и каталогом; правку глобального opencode.jsonc исполняет
  ИЦ. Не трогает код приложений. Секреты не появляются в файлах каталога, логах
  и отчётах (env/vault/auth.json + redact).
ports: control-plane/model-catalog.json + control-plane/telemetry/provider-health.jsonl + control-plane/live-model-catalog.json
capabilities: [capability-routing, report]
memory-zones: [provider-health-telemetry]
file-zones: [tools/key-rotator/, control-plane/model-catalog.json, control-plane/telemetry/, control-plane/live-model-catalog.json]
evidence-policy: независимый verifier PASS + commit/tag; живой прогон failover (Q-005.3) как доказательство
---

# Манифест спец-отдела «Ротатор моделей»

Полная карточка отдела: [[uas-special-rotator]] (03-Projects/uas-special-rotator.md).
DoD отдела — 8 пунктов; квест — 11-Quests/quests.md → Q-005 (6 подквестов).

## Слово владельца 20.12 — границы и уровни (пересмотр)

- **ИПТ — Институт Внедрения Передовых Технологий** (не только исследования: разработка и
  внедрение; тесно с ХПФ; свой реестр идей через telegram-capture; свои субагенты).
  Уровни: ИПТ — логический и верхнепрограммный; **ИЦ** — нижнепрограммный и системный;
  **ХПФ** — концептуально-эмпирический утилитарный; **ЦУ** — интеллектуально-межведомственный
  экосистемный гомеостаз.
- Для «Ротатора моделей» это значит: с **ИПТ** — исследование и внедрение решений по
  маршрутизации моделей (верхний уровень), с **ИЦ** — проба, телеметрия и нижний
  программный код (каналы, сторож), с **ЦУ** — приёмка и реестр, с **ХПФ** — рамка «толково».
- **Статус 17.12:** ротатор-плагин выключен словом владельца (Р-124): перенесён в
  `plugins-disabled/rotator-router.ts.disabled-20261217`; модели — на пинах агентов;
  возврат — только по слову владельца.

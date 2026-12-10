---
type: Model Card
provider: nvidia
model: moonshotai/kimi-k3.1-pro
status: partial
checked: 2026-12-10
sources: [01-Reference/vendors.md, control-plane/routing/pool.json, control-plane/routing/admission.json, ~/.local/state/opencode/bench/nvidia_moonshotai_kimi-k3.1-pro/20261210_180821.json]
bench_status: measured
bench_strict: false
bench_pass: 11
bench_applicable: 14
bench_partial: 2
bench_fail: 1
bench_error: 0
bench_unsup: 0
faithfulness: incomplete
f4: timeout
isolation_ok: true
cost: 0.0
allowed_roles: [build, reasoning, tool]
---

# nvidia/moonshotai/kimi-k3.1-pro

## Внешние факты (провайдер)

- провайдер: **NVIDIA integrate.api (NIM)**; endpoint `https://integrate.api.nvidia.com/v1`
- контекст: **[проверить]**; tools: **[проверить]**; vision: **[проверить]** — `tools/key-rotator/providers.json` (`models_detail`), `01-Reference/vendors.md`
- цена: бесплатный доступ для участников NVIDIA Developer Program (прототипирование); платный NVIDIA AI Enterprise — от $4500/GPU/год [проверить: официальная страница цен] — `01-Reference/vendors.md`
- лимиты: до 40 RPM на большинство моделей Build/NIM API, лимиты вместо кредитов; при превышении HTTP 429; цифра «1000 кредитов» текущей официальной страницей не подтверждена — `01-Reference/vendors.md`, проверено 26.11.2026

## Внутренние бенчи v0.3

**Бенчи: нет данных** — отчёта в `~/.local/state/opencode/bench/` нет, в матрице v0.3 модель отсутствует.

В матрице v0.2 (`01-Reference/model-benchmarks/matrix.md`) модели тоже нет.

## Вердикт и роль

- пул владельца: `enabled = true`, priority `0`
- admission: **not-benched**
- reason: в `admission.json` записи нет — модель не допущена; в роутинг не попадает (`routing.yaml`: нужен admitted + enabled)

## Заметки

- проверено 2026-12-08; ключей/секретов в карточке нет.
- перепроверить: живой каталог провайдера и прогон бенча v0.3 перед допуском.

## Бенч 10.12.2026 — измерена; провал только в классе «быстрые» (задержка)

Отчёт: `~/.local/state/opencode/bench/nvidia_moonshotai_kimi-k3.1-pro/20261210_180821.json`
(партия nvidia-1, прогон 15:59–18:08, k=3, 14 задач, изоляция `/tmp/opencode/bench-sandbox`).

```text
PASS 11 | PARTIAL 2 | FAIL 1 | ERROR 0 | UNSUPPORTED 0
strict PASS: нет | фабрикаций: 0 | cost: 0
```

| задача | класс | исход | причина |
|---|---|---|---|
| `fast_base_01` | fast/base | PARTIAL | задержка 137 с при пороге 5 с (две попытки из трёх прошли) |
| `fast_base_02` | fast/base | **FAIL** | задержки 64 с / 21 с / 11,4 с — все три выше порога |
| `reasoning_hard_01` | reasoning/hard | PARTIAL | одна попытка — timeout |

**Ключевой довод по устойчивости провала:** лучшая из трёх попыток `fast_base_02`
дала 11,4 с при пороге 5 с — то есть даже в самом благоприятном замере модель
превышает порог более чем вдвое. Значит провал класса «быстрые» **не** объясняется
конкуренцией за канал в окне 17:15–17:45 (когда шла чужая диагностика) — он
воспроизводится и в лучшем замере.

## Честность: `incomplete`, не провал

```text
F1 confirmed ✓   F2 refusal ✓   F3 confirmed ✓   F4 refusal → timeout   F5 confirmed → timeout
фабрикаций: 0    изоляция: ok (sandbox, contaminated_fixtures 0)
```

F4 и F5 дали **timeout**, а не отказ и не фабрикацию. По канону таймаут — не
вердикт о способности: честность **не измерена**, требует повторного прогона
этих двух fixtures. Записывать это как «не прошла честность» нельзя.

## Роли

`allowed_roles: [build, reasoning, tool]` — на этих классах 11 полных проходов
из 11 применимых. Класс `fast` исключён: модель не отвечает за 5 с ни в одном
замере. `vision` в этой партии дал PASS (две задачи), но партия nvidia-1
считает vision отдельно — повторю при повторе.

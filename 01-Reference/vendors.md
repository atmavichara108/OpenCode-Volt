---
type: Reference
title: Реестр вендоров
status: active
owner: Кафедра изучения вендоров (куратор AllIs Maya, линия Maya; агентный контур УАС)
timestamp: 2026-11-01
related:
  - docs/specs/vendors-chaurea-uas.md
  - 03-Projects/inception-application.md
  - 10-Deck/drafts/nvidia-letter-draft.md
  - 11-Quests/quests.md (Q-001)
---

# Реестр вендоров

## WIP-1 · goal (Р-039)

- **objective** (одобрение ЦУ 2026-11-01, ref vendors-wip1-approve): «Реестр вендоров-0 (NVIDIA) — единая точка «мы ↔ вендор»: контакт, продукты, квоты/лимиты, канал связи, статус.»
- **criteria:**
  1. файл `01-Reference/vendors.md` существует;
  2. запись NVIDIA заполнена по 5 полей, каждое поле либо sourced-факт со ссылкой на источник, либо честная метка `[проверить]`;
  3. ни одного секрета (пароли/ключи/токены) в файле;
  4. в `00-INDEX.md` есть ссылка `[[vendors]]`.
- **kill:** если факт по полю не подтверждается источником волта и нечем проверить сейчас — пишем «[проверить: <как проверить>]», НЕ додумываем; если начались обязательства/деньги — стоп, эскалация куратору.

## Назначение кафедры и красные линии

Кафедра изучения вендоров (линия Maya, агентный контур УАС; сессия `ses_eV2O1NnTDdkWQ1sf8BU1m6o`, `04-Memory/peer-registry.md`) ведёт этот реестр — единую точку «мы ↔ вендор» по контакту, продуктам, квотам/лимитам, каналу связи и статусу. Письма от имени владельца идут из реестра отправителей представителя.

**Красные линии кафедры:**
- Обязательства/деньги/подписи — только по явному слову владельца.
- Секреты — через Ворота (owner-gate), не в репо; в этом файле секретов нет и быть не должно.
- Переписка от имени владельца — только из реестра отправителей представителя, со следом «кто внутри».

## Реестр (сводка)

| Вендор | Контакт | Продукты | Квоты/лимиты | Канал связи | Статус | Обновлено |
|---|---|---|---|---|---|---|
| **NVIDIA** | Developer Program member since 09/26; аккаунт Atmavichara108 (msivyhin@gmail.com), профиль Industry HPC/Scientific Computing, организация re-search.wiki | NIM/Nemotron (build.nvidia.com), NGC/blueprints (NeMo, Dynamo, NIM), Inception, DLI, nemotron-3.5-content-safety, NIM API (integrate.api.nvidia.com) | до 40 RPM на большинство моделей (Build/NIM API, лимиты вместо кредитов); «1000 кредитов» — [проверить]; рост — Credit & Rate-Limit Increase Request; заявка Inception — ready (Q-001.1) | письма домена re-search.wiki (mail-hub); исходящий rudra108@re-search.wiki; адресат 10-23 — nvidia-inception@; линия Maya | warm — письмо-знакомство отправлено 10-23, ответ [проверить]; заявка Inception готовится | 2026-11-01 |
| **Genmail** | msivyhin@gmail.com (аккаунт владельца, платная подписка) | облачный почтовый исполнитель рутины | по подписке — [проверить: тариф/лимиты] | папк-шина: Genmail→папки→mbsync→mail-hub (Р-067 узел 1 / Р-068-А) | active-кандидат (scope назначает Maya) | 2026-11-01 |
| **AMD Radeon Cloud** | консоль Radeon Cloud, ключ API вида `rc-…` (значение ключа в репозиторий не пишется) | Token Factory (OpenAI-совместимый API), модель-сервис на своём инстансе, AMD Developer Cloud, Instinct Evaluation Program | Token Factory: 30 RPM на ключ / 120 RPM на IP / 8 конкурентных запросов на ключ; шлюз — 20 RPM на аккаунт (окно 60 с); дневная квота в pts, сброс 00:00 UTC+8 (16:00 UTC); наша учётка — 1 pt/сутки; HTTP 429 при превышении | документация Radeon Cloud (amd-aim.github.io/radeon-cloud-docs); поддержка программ AMD — [проверить] | кандидат для new-api шлюза; не подключались | 2026-11-26, уточнено 07.12.2026 |

> Остальные вендоры (GitHub и др.) — по стратегическому слову владельца, пока не заполняем. AMD Radeon Cloud и блок альтернативных вендоров заполнены по явному запросу владельца 2026-11-26 (разделы ниже, T-195/T-196).

## Запись NVIDIA

### 1. Контакт
- Членство **NVIDIA Developer Program — member since 09/26**, профиль **Industry HPC/Scientific Computing**, организация **re-search.wiki**. Слово владельца 2026-10-23 (basis: quoted): «мы уже имеем членство в NVIDIA Developer Program с сентября (member since 09/26), profile HPC/Scientific Computing, и нам нужен доступ к квотам для развития открытой экосистемы агентных систем». Источник: `03-Projects/inception-application.md`.
- Аккаунт NVIDIA: **Atmavichara108 / msivyhin@gmail.com** (Max Rudra). Учётка личная — для портальной части (Developer Program, Members Area / My Developer Profile). Факт 10-22: вкладка Developer Program у учётки уже есть — запрос можно вести из этой учётки, письмо связано с ней (профиль → Project Description). Источники: `03-Projects/inception-application.md`, `10-Deck/drafts/nvidia-letter-draft.md`.

### 2. Продукты (релевантные нам)
- **Эндпоинты NIM/Nemotron (build.nvidia.com, blueprints)** — цель: испытание целостности экосистемы на NVIDIA NIM (квест Q-001.3); GitHub-проекты экосистемы — github.com/atmavichara108 (dv-hub, OpenCode-Volt). Источники: `10-Deck/drafts/nvidia-letter-draft.md`, `11-Quests/quests.md`.
- **nemotron-3.5-content-safety** — кандидат в guardrail-эндпоинт pre-send гейта (15 автоматических проверок), заявлен в письме; роль модели-актуатора `[проверить: проба в Ability Lab — в аудите 10-13 статус «поиском не подтверждён» (06-Audits/2026-10-13-institute-case-nvidia-agents-infra.md)]`. Источник: `10-Deck/drafts/nvidia-letter-draft.md`.
- **NGC / catalogs и blueprints (NeMo, Dynamo, NIM)** — разведка, квест Q-001.6 (ready). Источник: `11-Quests/quests.md`.
- **NVIDIA Inception** — бесплатные cloud credits от NVIDIA и партнёров, preferred pricing на железо/софт, доступ к DGX-климатам и программам обучения (DLI), VC-сеть, бейджи, members-only newsletter (из открытого описания). Источник: `03-Projects/inception-application.md`.
- **DLI-курсы** — обучение в составе Inception; курс «Securing Agents With OpenShell and NemoClaw» — квест Q-001.2 (ready). Источники: `03-Projects/inception-application.md`, `11-Quests/quests.md`.
- **NemoClaw / OpenShell** — open-source reference stack безопасных агентов (Docker + K3s, policy-слои в контейнере); кандидат в Ability Lab (сравнение с нашей permission-моделью; известные обходы изоляции — обязательная часть протокола). Источник: `06-Audits/2026-10-13-institute-case-nvidia-agents-infra.md`.
- **DGX Cloud grants / DGX Spark** — входят в выгоды Inception; DGX Spark (GB10, 128 ГБ) подтверждён как продукт (CES 2025) — «перспектива, не текущая задача». Источники: `03-Projects/inception-application.md`, `06-Audits/2026-10-13-institute-case-nvidia-agents-infra.md`.
- **NIM / NIM API (API Catalogue build.nvidia.com)** — хостинговые эндпоинты моделей (в т.ч. Nemotron), OpenAI-совместимый базовый URL `https://integrate.api.nvidia.com/v1`, авторизация `Authorization: Bearer $NVIDIA_API_KEY` (ключ — персональный ключ NGC с сервисом Public API Endpoints; значение ключа в репозиторий не пишется). Бесплатный доступ для участников NVIDIA Developer Program — для прототипирования; скачиваемые NIM-микросервисы — исследования, разработка и тестирование на до 16 GPU. Источники: `docs.api.nvidia.com/nim/docs/run-anywhere`, `build.nvidia.com/llms.txt`; проверено 26.11.2026.
- **NVIDIA AI Enterprise** — лицензия для производства после исчерпания бесплатного/trial доступа; ценообразование **от $4500 за GPU в год**; доступен **90-дневный trial** NVIDIA AI Enterprise. Источник: `docs.api.nvidia.com/nim/docs/run-anywhere`; цена и условия trial — **[проверить: официальная страница ценообразования NVIDIA AI Enterprise и условия 90-дневного trial]**; проверено 26.11.2026.
- **Бонусы для агентных контуров** — специализация **Agentic AI** в программе NVIDIA Partner Network (NPN) — **[проверить: официальная страница специализации NPN Agentic AI]**; отдельной бонусной программы для агентных контуров не найдено (поиск 26.11.2026, официальный источник не обнаружен).
- **GPU-стек / драйверы / CUDA** — `[проверить: применимость на нашем железе источником волта не подтверждена — ThinkPad P51 с Quadro старшего поколения; применимость TensorRT-LLM там же помечена [проверить]. Как проверить: bench/проба при появлении NVIDIA-GPU в контуре]`. Источник: `06-Audits/2026-10-13-institute-case-nvidia-agents-infra.md`.

### 3. Квоты/лимиты
- **NVIDIA Build free-tier: 1000 кредитов / 40 RPM** — ПОДТВЕРЖДЕНО (проверка фактов живым веб-поиском 10-13: forums.developer.nvidia.com, обзоры NIM free tier). Источник: `06-Audits/2026-10-13-institute-case-nvidia-agents-infra.md`.
- **Официальный путь роста: Credit & Rate-Limit Increase Request** на developer-форумах — процесс запроса, не автоматическое расширение; «5000 кредитов / 200 RPM при верификации корпоративной почтой» — ЧАСТИЧНО, апгрейд free-tier RPM не гарантирован ответами форумов. Источник: тот же аудит.
- **Позиция письма: правильный канал, не исключение** — «We're not asking to bypass limits — we're asking how a project like ours can grow inside NVIDIA's ecosystem the right way» (обходных исключений не просим). Источник: `10-Deck/drafts/nvidia-letter-draft.md`.
- **NVIDIA Build / NIM API — лимиты вместо кредитов** — кредитная система build.nvidia.com заменена лимитами trial usage (сентябрь 2025, заявление сотрудника NVIDIA на форуме разработчиков): до **40 RPM** на большинство моделей, лимит варьируется по модели и не публикуется; личный лимит отображается в верхнем правом углу панели build.nvidia.com; кредитного баланса и дневной квоты нет. При превышении — **HTTP 429**. Официального способа повысить лимит бесплатного аккаунта нет; путь роста — Credit & Rate-Limit Increase Request на форумах разработчиков (не автоматическое расширение). Источники: `build.nvidia.com/api/runtime/content/help-center-faq.yaml`, `docs.api.nvidia.com/nim/`, `forums.developer.nvidia.com`; проверено 26.11.2026.
- **Цифра «1000 кредитов / 40 RPM» в сводке реестра** — требует уточнения: кредитная модель заменена лимитами, цифра 1000 текущей официальной страницей не подтверждена. Статус: **[проверить: build.nvidia.com и справочный центр NIM]**.
- **Заявка в NVIDIA Inception** — бесплатная регистрация без взносов и дедлайнов, стадия пред-стартапа; proposed credits usage: **$500–1000** на прототипирование и тестирование в первый месяц; статус **Q-001.1 ready** — подаёт владелец, текст у ЦУ. Источники: `03-Projects/inception-application.md`, `11-Quests/quests.md`; проверено 26.11.2026.
- **Забор NIM-кредитов + проверка целостности на Nemotron** — Q-001.3 (ready), предусловие: Q-001.1 или free-кредиты. Источник: `11-Quests/quests.md`.
- **Платный dedicated NIM** — Q-001.7 parked: «решение владельца о бюджете» (без слова владельца не оцениваем). Источник: `11-Quests/quests.md`.
- **Метахаб квот (10 компаний)** — Q-002: предусловие «письмо NVIDIA ✓»; рассылка писем Q-002.1 — ready. Источник: `11-Quests/quests.md`.

### 4. Канал связи
- **Почта — домен re-search.wiki (mail-hub)**; исходящий адрес **rudra108@re-search.wiki**; получатель письма 10-23 — **nvidia-inception@**. Источники: `03-Projects/inception-application.md`, `04-Memory/active-context.md` (фокус 2026-10-23, ночь: «письмо отправлено (nvidia-inception@, 250)»).
- **Хаб почты жив**: dkim/spf/dmarc = pass подтверждены заголовками; спам у Gmail — прогрев. Источник: `04-Memory/active-context.md`.
- **Переписку от имени владельца ведёт линия Maya**; primary кафедры — **AllIs Maya** (слово владельца 11-01: «примари — AllIs Maya; отдельный агент не нужен»). Источник: `04-Memory/peer-registry.md` (строка кафедры).
- Учётка **msivyhin@gmail.com** — личная, для портальной части; переписка от имени владельца — не через неё. Источники: `03-Projects/inception-application.md`, `10-Deck/drafts/nvidia-letter-draft.md`.

### 5. Статус
- **warm** — членство активно (member since 09/26); письмо-знакомство отправлено **10-23** (адресат nvidia-inception@). Источник: `04-Memory/active-context.md`.
- Ответ NVIDIA — `[проверить: ящик mail-hub / письма NVIDIA — ответа нет ни в одном источнике волта; проверить при вытягивании писем (Q-001.4)]`.
- Заявка Inception — **готовится** (Q-001.1 ready; подаёт владелец). Источник: `11-Quests/quests.md`.
- Вытягивание писем NVIDIA + разбор анонсов — **Q-001.4 active** (владелец ЦУ; предусловие mail-hub ✓). Источник: `11-Quests/quests.md`.
- Первое дело кафедры — этот реестр-0 (квест **Q-009**, active). Источники: `04-Memory/peer-registry.md`, `11-Quests/quests.md`.

## Запись Genmail

### 1. Контакт
- Аккаунт владельца **msivyhin@gmail.com**, платная подписка Genmail подключена. Слово владельца 2026-11-01 (basis: quoted, через Maya): «у меня подключён genmail к msivyhin на платной подписке и он уже там много что сделал». Источник: `01-Policies/decisions-registry.md` (Р-068).
- Genmail работает на личном аккаунте владельца; переписка от имени владельца — только через реестр отправителей представителя (красные линии Р-064), не через сам аккаунт Genmail. Источники: `01-Policies/decisions-registry.md` (Р-064), этот файл (красные линии кафедры).

### 2. Продукт
- **Облачный почтовый исполнитель рутины** — внешний подрядчик переписки/рутины; в реестре вендоров присутствует как внешний исполнитель, не как поставщик моделей. Источник: `01-Policies/decisions-registry.md` (Р-068).
- Смысл заведения в реестре — распределение работы: слово владельца 2026-11-01 (basis: quoted): «можно с ним распределить как то работу, повесить на него всю рутину». Источник: `01-Policies/decisions-registry.md` (Р-068).

### 3. Квоты/лимиты
- Квоты — **по платной подписке**; точные лимиты `[проверить: кабинет/тариф Genmail — слово владельца]`.
- Смысл задачи не в квотах, а в объёме рутины (слово владельца: «повесить на него всю рутину»). Источник: `01-Policies/decisions-registry.md` (Р-068).

### 4. Канал связи
- **Почтовая папк-шина — узел 1 механики стыка Р-067 (Р-068-А)**: Genmail работает только в назначенном scope рутины, пишет результат в свои папки, mbsync забирает, один хозяин на направление, владелец только смотрит результат. Источники: `01-Policies/decisions-registry.md` (Р-067, Р-068).
- Ведомства шины: **Maya** (куратор внешней линии) + **Приложения** (дом mail-hub) + **ИС** (инструменты). Точная схема папок — предложение Maya, канон — слово владельца. Источник: `01-Policies/decisions-registry.md` (Р-068-А).
- Слово владельца (basis: quoted): «нужно только продумать как вас соеденить чтобы у вас был прямой мост а не так чтобы я копипастил между вами». Источник: `01-Policies/decisions-registry.md` (Р-068).

### 5. Статус
- **active-кандидат**: scope рутины назначает Maya (линия Р-067); доступ Genmail — только в назначенный scope (красная линия Р-068). Источник: `01-Policies/decisions-registry.md` (Р-068).

### 6. Границы (красные линии)
- **Обязательства/деньги по подписке** — только по слову владельца (факт подключения зафиксирован словом 2026-11-01). Источник: `01-Policies/decisions-registry.md` (Р-064).
- **Доступ к аккаунту и папкам Genmail** — только в назначенный scope рутины. Источник: `01-Policies/decisions-registry.md` (Р-068-А).
- **Секреты** — Ворота (owner-gate), не в репо; в этом файле секретов нет и быть не должно. Источники: красные линии кафедры в этом файле, `01-Policies/decisions-registry.md` (Р-064).

## Запись AMD Radeon Cloud

### 1. Контакт
- Платформа **AMD Radeon Cloud** (amd.com); документация pública — `amd-aim.github.io/radeon-cloud-docs`. **Token Factory доступен только на Китайском сайте** (базовый URL `https://developer.amd.com.cn/radeon/api/v1`). Источник: `radeon-cloud-docs/api/overview/`, `radeon-cloud-docs/api/authentication/`; проверено 26.11.2026.
- Аккаунт AMD; API-ключ Token Factory вида `rc-…` (48 hex-символов) — **значение ключа в репозиторий не пишется**. Источник: `radeon-cloud-docs/api/authentication/`; проверено 26.11.2026.
- Каноническое имя провайдера в контуре Ротатора — **amd-radeon**; `amd` — алиас-дубль того же endpoint и того же ключа, общий один счётчик; в пул-UI `amd` — пустая запись (все модели выключены), рабочий — `amd-radeon`. Источник: `tools/key-rotator/providers.json`, `control-plane/routing/pool.json`; проверено 07.12.2026.

### 2. Продукты (релевантные нам)
- **Token Factory** — хостинг моделей на Radeon GPU через OpenAI-совместимый API (базовый URL `https://developer.amd.com.cn/radeon/api/v1`); ключ `rc-…` передаётся в заголовке `Authorization: Bearer` или `x-api-key`; также поддерживается конверт Anthropic на `/v1/messages`. Не требует запуска инстанса и не расходует кредиты; перечень моделей определяется платформой. Источник: `radeon-cloud-docs` (guides/token-factory, api/overview, api/authentication); проверено 26.11.2026.
- **Каталог моделей (динамический):** состав определяется платформой и может меняться без анонса. На дату проверки в пуле видны Clef, Gemma-4-31B-IT, MiniCPM-V-4.7 (в бенчах нет); Qwen3.8-Flash-Next ушёл с провайдера (404). Источник: `radeon-cloud-docs` (introduction, guides/token-factory, api/rate-limits, api/usage); `developer.amd.com.cn/radeon/tokenfactory` (SPA-оболочка); проверено 07.12.2026.
- **Модель-сервис на своём инстансе** — собственный ключ вида `sk-…` на карточке инстанса; перед инстансом нет шлюза с лимитами (ограничивает только сам инстанс: очередь vLLM, GPU). Источник: `radeon-cloud-docs/api/rate-limits/`; проверено 26.11.2026.
- **AMD Developer Cloud, Instinct Evaluation Program, Radeon Test Drive, AI & HPC Cluster** — программы облачного доступа AMD (в т.ч. Instinct MI300X/MI325X, Radeon рабочие станции). Источник: `amd.com/en/developer/resources/cloud-access.html`; проверено 26.11.2026.

### 3. Квоты/лимиты (Token Factory)
- **Платформенное поступление (на API-ключ):** 30 RPM, 8 конкурентных запросов; **на IP-адрес:** 120 RPM (где edge передаёт доверенный адрес клиента). Источник: `radeon-cloud-docs/api/rate-limits/`; проверено 26.11.2026.
- **Шлюз (на аккаунт):** 20 RPM на аккаунт (скользящее окно 60 с); **дневная квота в pts** (Token Factory points), сброс 00:00 UTC+8 / 16:00 UTC; наша учётка — **1 pt/сутки** (факт 19.11, providers.json); поля API с суффиксом `_usd` (`daily_cost_limit_usd`, `daily_cost_remaining_usd` и др.) несут **pts, не доллары**; чтение расхода — `GET /v1/usage` и заголовки `X-RateLimit-Limit-User-Daily-USD` и др. в каждом ответе. Пример из справки (лимит дня $10, использовано $1.8412) — **не наша учётка**; [$10 против отчёта $1 — **[проверить: фактическая дневная квота нашей учётки не опубликована]**]. Источник: `radeon-cloud-docs/api/rate-limits/`, `radeon-cloud-docs/api/usage/`; проверено 26.11.2026, уточнено 07.12.2026.
- **При превышении — HTTP 429** с заголовком `Retry-After`; коды браузера/шлюза: `token_rate_limit_exceeded`, `ip_rate_limit_exceeded`, `token_concurrency_rate_limit_exceeded` и др. Источник: `radeon-cloud-docs/api/rate-limits/`; проверено 26.11.2026.
- **Кредиты на инстансы (AMD Developer Cloud):** 1 кредит ≈ 1 GPU-час — **[проверить: соотношение кредит/GPU-час в актуальных правилах AMD Developer Cloud]**; пример из документации: 25 бесплатных часов ≈ $50 на MI300X, срок 10 дней, требуется платёжная карта. Источник: `amd.com/en/developer/resources/cloud-access.html`; проверено 26.11.2026.

### 4. Бонусы и программы для новых аккаунтов
- **AMD AI Developer Program** — бесплатно, **+$100 кредитов AMD Developer Cloud** сразу после присоединения; бесплатные курсы DeepLearning.AI (1 месяц), приватный Discord с инженерами AMD, ежемесячный розыгрыш Radeon/Ryzen. Источники: `developer.amd.com/ai-developer-program/`, `amd.com/en/developer/resources/technical-articles/2026/the-new-amd-ai-developer-portal.html`; проверено 26.11.2026. [$100 кредитов — цифра из технической статьи AMD 16.03.2026 и сообщества AMD; сверить в портале программы.]
- **AMD AI Start-Up Program** — **$10,000 USD кредитов AMD Developer Cloud** для подходящих стартапов и open-source проектов на ROCm, общий доступ к CI, еженедельные консультации инженерии AMD; ответ на заявку — примерно через неделю; контакт `ai_start_up_program@amd.com`. Источник: `amd.com/en/developer/programs/ai-start-up-program.html`; проверено 26.11.2026.
- **Instinct Evaluation Program** — оценка GPU AMD Instinct через облачных партнёров AMD для стартапов, компаний и ISV; ответ команды программы — в течение двух недель; ёмкость и сроки зависят от партнёра. Источник: `amd.com/en/products/accelerators/instinct/eval-request.html`, `amd.com/en/developer/resources/cloud-access.html`; проверено 26.11.2026.

### 5. Канал связи и статус
- **Канал связи** — публичная документация и порталы программ AMD; электронная почта поддержки программ — **[проверить]**.
- **Статус** — кандидат для new-api шлюза (Token Factory — OpenAI-совместимый); не подключались, реальных вызовов не было. Источник: официальная документация Radeon Cloud (amd-aim.github.io/radeon-cloud-docs); проверено 07.12.2026.

## Альтернативные вендоры (оценка для new-api шлюза)

Оценка по данным, проверенным 26.11.2026. В столбце «Официальный источник квот» — страница вендора с открытыми квотами/тарифами; где официальный источник не подтверждён — метка `[проверить]`. Никаких ключей/токенов не записывается.

| Вендор | Бесплатный тариф (квота) | OpenAI-совместимый API | Официальный источник квот (URL) | Оценка для new-api шлюза | Дата проверки |
|---|---|---|---|---|---|
| **Mistral** | Free mode — ключ API без платёжной карты, лимиты не опубликованы (показываются в консоли после входа); конфликт страниц (Free mode vs необходимость оплаты) нерешён — [проверить]. | Да (структура OpenAI чат-комплешнс на `api.mistral.ai/v1/chat/completions`; совместимость не заявлена официально) | `mistral.ai` / `docs.mistral.ai` — [проверить: официальная страница квот] | Косвенно — через роутеры (OpenRouter/HF); прямой доступ [проверить] | 26.11.2026 |
| **Google (Gemini)** | Бесплатный tier на семействе Flash/Gemma и др.; лимиты RPM/TPM/RPD на проект, не публикуются (смотреть в AI Studio); без карты; контент бесплатного tier может использоваться для обучения продуктов Google | Да — `https://generativelanguage.googleapis.com/v1beta/openai/` | `aistudio.google.com/docs/rate-limits` (официально) | Широкий набор бесплатных моделей, но нет фиксированных published лимитов — сложно для планирования шлюза; обучение на данных — риск конфиденциальности | 26.11.2026 |
| **Groq** | Бесплатный план: 30 RPM / 1 000 RPD / 8 000 TPM / 200 000 TPD на `openai/gpt-oss-120b`, `gpt-oss-20b`, `qwen/qwen3.8-27b` (на организацию и модель); карта не нужна | Да — `https://api.groq.com/openai/v1` | `groq.com` (страница rate limits) — [проверить: точный URL официальной страницы] | Хороший кандидат: чёткие лимиты, OpenAI-совместимость, данные не удерживаются по умолчанию | 26.11.2026 |
| **Cohere** | Trial ключ при регистрации: 1 000 вызовов/месяц, 20 RPM на чат-модель; без карты; не для продакшена/коммерции; обучение на данных, за исключением отключения в Data Controls | Да — `https://api.cohere.ai/compatibility/v1` | `cohere.com` (pricing/rate limits) — [проверить: точный URL] | Ознакомительный, не production/коммерческий | 26.11.2026 |
| **SambaNova Cloud** | Бесплатный tier пока нет привязанной платёжной карты: 20 RPM / 20 RPD / 200 000 TPD на модель (`gpt-oss-120b`, `gemma-4-31B-it` и др.); модели Preview — могут быть удалены без предупреждения | Да — `https://api.sambanova.ai/v1` | `sambanova.ai` (страница лимитов SambaCloud) — [проверить: точный URL] | Можно пробовать; Preview-статус — риск для шлюза | 26.11.2026 |
| **OpenRouter** | Модели с суффиксом `:free`: 20 RPM / 50 запросов/день (до 10 USD покупки кредитов), 1 000/день при 10+ USD покупок; без покупки доступен лимит 50/день | Да — `https://openrouter.ai/api/v1` | `openrouter.ai` (документация, лимиты бесплатных моделей) | Сильный кандидат как агрегатор шлюза (роутер между бесплатными моделями вендоров) | 26.11.2026 |
| **Cerebras** | Бесплатного tier нет; разовый trial $5 (требуется верифицированная платёжная карта, истекает через 30 дней): 5 RPM / 30 000 uncached TPM на `gpt-oss-120b` | Да — `https://api.cerebras.ai/v1` | `cerebras.ai` (FAQ лимитов, страница ценообразования) — [проверить: точный URL] | Trial, не бесплатный tier — не для устойчивого шлюза | 26.11.2026 |
| **Together AI** | Бесплатных trial нет; минимальная покупка кредитов $15; два эндпоинта с нулевой ценой (Ternary Bonsai 27B, Tev1 4B Experimental) — условия доступа неизвестны — [проверить] | [проверить: `api.together.xyz/v1`] | `together.ai/pricing` — [проверить: точный URL и условия бесплатных эндпоинтов] | Платный по умолчанию — не для бесплатного шлюза без слова владельца | 26.11.2026 |
| **Cloudflare Workers AI** | 10 000 Neurons/день бесплатно (планы Workers Free и Paid); 300 RPM на текстовую генерацию; при исчерпании на Free — отказ до сброса 00:00 UTC | Да — `https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/v1` | `developers.cloudflare.com/workers-ai/` (pricing, limits) | Хороший кандидат; контент не используется для обучения моделей | 26.11.2026 |
| **HuggingFace** | Бесплатным пользователям ежемесячных кредитов на Inference Providers нет («None»); PRO — $2/месяц | Да — `https://router.huggingface.co/v1` | `huggingface.co/docs/inference-providers/pricing` | Не является источником бесплатного вывода без PRO-подписки | 26.11.2026 |

## Следующие шаги

1. Ждём ответа NVIDIA на письмо 10-23 — при новом письме обновить эту запись (вытягивание писем — Q-001.4).
2. По стратегическому слову владельца — записи AMD, GitHub (и др.); до слова владельца не заполняем.
3. Реестр отправителей представителя — линия Maya: переписка от имени владельца только из него, со следом «кто внутри».
4. Обновление записи при новом письме/квоте/решении по заявке Inception (Q-001.1) и по Credit & Rate-Limit Increase Request.

## Процедура обновления записи (письмо → реестр)

Статус: НЕ ПРОГОНЯЛОСЬ — написана заранее; живой прогон — когда ЦУ/линия Maya дадут разрешённый read-only маршрут (mail-hub, read-only по назначенным папкам — узел 1 Р-067 в миниатюре). Прямой IMAP кафедре не выдаётся: учётка — Ворота (решение ЦУ, ref vendors-wip2-approved).

1. **Источник письма.** Письмо в назначенной папке mail-hub (read-only). В реестр идут только метаданные: отправитель, дата, тема, суть по полям; содержимое с секретами/чувствительными данными в файл не попадает (Р-Д-006).
2. **Что обновляем (5 полей).** Контакт — новый канал/адрес; продукты — новые релевантные линии; квоты/лимиты — новые числа/тарифы с источником; канал связи — стадия переписки; статус — cold/warm/active + факт ответа/неответа.
3. **Мета полей.** Дата в колонке «Обновлено»; строка в «Источники» вида «письмо от <X>, <дата>, папка mail-hub (read-only)», при наличии — квест (Q-001.4).
4. **Обязательства/деньги/подписи в письме — СТОП.** Не подтверждаем, не согласуем, не отвечаем: фиксируем ФАКТ просьбы, не факт согласия; эскалация куратору (Maya) и ЦУ. Ответ вендору — только через реестр отправителей представителя (линия Maya), не из реестра; до вставания узла 1 не отвечаем.
5. **kill-условие.** Нет разрешённого маршрута — процедура остаётся непрогоном, а факт недоступности пишется как `[проверить: <как проверить>]`; додумывать переписку по памяти — нельзя.

6. **Веб-мониторинг (компетенция кафедры, канон спеки).** Источники публичных квот/тарифов/новостей вендора; проверка — по циклу; результат сверяется с полями «Квоты/лимиты» и «Продукты»; каждое обновление — с источником и датой. Источник: `docs/specs/vendors-chaurea-uas.md` (компетенция «мониторинг новостей/тарифов/квот (почта + веб)»). ФАКТ ПРОВЕРКИ 2026-11-05 (basis: quoted, evidence кафедры): websearch ×3 — ноль результатов; docs.api.nvidia.com/nim/docs/rate-limits и /frequently-asked-questions — 404 с хоста кафедры; источник квот на сегодня — только `06-Audits/2026-10-13-institute-case-nvidia-agents-infra.md`; статус веб-канала NVIDIA: `[проверить: egress/актуальные URL — сигнал ИС]`. УТОЧНЕНИЕ 2026-11-08 (basis: quoted, evidence кафедры): LunaRoute `web_search` (provider brave) РАБОТАЕТ — 5 результатов по NVIDIA Inception; резервный канал восстановлен. Контент — third-party блоги: недоверенный по контуру C4, НЕ источник полей реестра без официальной страницы. Официальные лимиты NVIDIA: `[проверить: официальная страница лимитов — сохраняется]`. Журнал веб-мониторинга (append-only): `01-Reference/vendors-monitor-log.md` — проверки фиксируются там по циклу.

## Источники

| Файл волта | За что отвечает |
|---|---|
| `03-Projects/inception-application.md` | Контактные данные NVIDIA-аккаунта и членства, состав программы Inception, proposed credits usage ($500–1000), что просим. |
| `10-Deck/drafts/nvidia-letter-draft.md` | Текст письма-знакомства (черновик v1, ssot:false): продукты и цели, позиция «правильный канал, не исключение», content-safety как guardrail. |
| `11-Quests/quests.md` | Квесты Q-001.* (путь разработчика NVIDIA) и Q-009 (реестр-0 кафедры вендоров). |
| `04-Memory/active-context.md` | Факт отправки письма 10-23 (nvidia-inception@, 250), состояние mail-hub (dkim/spf/dmarc = pass). |
| `04-Memory/peer-registry.md` | Строка кафедры: линия Maya, куратор AllIs Maya, спека, первое дело — реестр вендоров-0. |
| `06-Audits/2026-10-13-institute-case-nvidia-agents-infra.md` | Квоты free-tier (1000 кредитов / 40 RPM), процесс Credit & Rate-Limit Increase Request, кандидаты (NemoClaw, content-safety), оценка нашего железа. |
| Письмо ЦУ ref genmail-vendor-row (2026-11-01) | Заказ строки Genmail в реестре вендоров; содержание взятого блока. |
| `01-Policies/decisions-registry.md` (Р-068) | Канон Genmail-моста: папк-шина (узел 1 Р-067), ведомства шины (Maya + Приложения + ИС), красные линии; слово владельца 2026-11-01. |
| `docs.api.nvidia.com/nim/docs/run-anywhere` | NIM / NIM API, AI Enterprise от $4500/GPU/год, 90-дневный trial, бесплатный доступ для NVIDIA Developer Program |
| `build.nvidia.com/api/runtime/content/help-center-faq.yaml` | 40 RPM на большинство моделей, без оплаты за токены, лимит на панели build.nvidia.com |
| `programs.nvidia.com/phoenix/application?program=inception` | Заявка в Inception, требования к компании и контактам |
| `nvidia.com/en-us/startups/` | Условия и выгоды Inception (бесплатно, без взносов и дедлайнов) |
| `amd-aim.github.io/radeon-cloud-docs/api/rate-limits/` | Token Factory: 30 RPM ключ, 120 RPM IP, 8 конкурентных, дневной pts, HTTP 429 |
| `amd-aim.github.io/radeon-cloud-docs/api/usage/` | Пример квоты: лимит дня $10, использовано $1.8412 (пример из справки) |
| `amd-aim.github.io/radeon-cloud-docs/api/overview/` | Базовый URL `https://developer.amd.com.cn/radeon/api/v1`, только Китайский сайт |
| `amd-aim.github.io/radeon-cloud-docs/api/authentication/` | Формат ключа `rc-…` (без значения), Token Factory |
| `amd.com/en/developer/programs/ai-start-up-program.html` | AMD AI Start-Up Program: $10,000 USD кредитов |
| `developer.amd.com/ai-developer-program/` | AMD AI Developer Program: бесплатно, $100 кредитов |
| `amd.com/en/developer/resources/cloud-access.html` | Cloud evaluation programs, 25 часов ≈ $50, Instinct Evaluation Program |
| `amd.com/en/products/accelerators/instinct/eval-request.html` | Instinct Evaluation Program (стартапы, ISV, ответ за 2 недели) |
| `amd-aim.github.io/radeon-cloud-docs/guides/token-factory/` | Token Factory: бесплатный, цены в pts за 1M токенов, дневной кап в pts |
| `amd-aim.github.io/radeon-cloud-docs/api/usage/` | GET /v1/usage: daily_cost_limit_usd, daily_cost_remaining_usd (pts, а не доллары) |
| `developer.amd.com.cn/radeon/tokenfactory` | Token Factory SPA-оболочка, только китайский сайт |

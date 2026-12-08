---
type: Registry
title: Реестр ведомств — живые сессии (канон адресации)
description: Единственный источник правды по адресам peer-comms. Слово владельца 2026-08-30/18-10 (калибровка).
timestamp: 2026-10-29
---
# Реестр ведомств (канон адресации)

Слово владельца (10-18, basis: quoted): «калибровка сессий\ведомств которые у меня
открыты в одном окне, это теже самые изначальные сессии... сначала калибруйся с
ними раз и навсегда».

| Ведомство | Session ID | Агент | Каталог | Роль |
|---|---|---|---|---|
| Инженерный центр (ИЦ) | ses_ece7b76c8ffeOkYZqZe38QbTVx | Master-enginer (реестр имён Р-Д-009) | ~/dotfiles | инженерный центр, dotfiles |
| Мастерская Багфикс | ses_eda56e1d3ffeyC6AIk1mwgxw1L | sysop | ~/dotfiles | багфикс-цех |
| Абилити лаб | ses_ecaf0b603ffezygMvp7QG3Iq8h | **Dr.Who** | ~/Projects/ability-lab | лаборатория способностей (переезд 2026-10-19, sessionID не менялся; primary Dr.Who — Р-007, слово владельца 10-19; субагент lab-instrument) |
| Институт Передовых Технологий (ИПТ) | ses_ecb58b307ffeqrigRxoUEWoXZs | Institute (Р-Д-009) | ~/Projects/OpenCode-Vault | исследования |
| Храм Практической Философии (ХПФ) | ses_ec84b638fffenmF4JQj5a8a2a9 | Philosopher (Р-Д-009) | ~/Projects/OpenCode-Vault | структурные/философские концепты |
| Центральный Узел (ЦУ, я) | ses_eceb23a71ffeJO9QnFou8VngZC | Hubmaster (Р-Д-009) | ~/Projects/OpenCode-Vault | координация |
| Control-top (координатор SSA) | ses_ed5fcec4effeZKwSoEmMe6Swlk | Top-manager (Р-Д-009) | ~/Projects/SSA/control | SSA-поток, владелец-панель |
| Смотритель ДВ-Хаб | ses_ea5bee799ffes5WDriyP61xyB5 | Смотритель ДВ (Dv-custodian; манифест docs/org/dv-hub-custodian.md = active 2026-10-31, вердикт УАС bc0fa5c5; файл агента .opencode/agent/dv-custodian.md, коммит 49a26ad) | ~/Projects/dv-hub + ~/Projects/dv-project + ~/tools/dv-quartz | смотритель проекта ДВ-Хаб (слово владельца 2026-10-24, basis: quoted: «от ныне назначаю тебя смотрителем проекта дв-хаб»); три репозитория: dv-hub (код/платформа, github.com/atmavichara108/dv-hub) + dv-project (база знания движения, submodule context/ в dv-hub, github.com/atmavichara108/dv-project) + dv-quartz (витрина/publication движка Quartz v4, github.com/atmavichara108/dv-quartz, третий выявлен 2026-11-01); контрибьюторы — через сессию «Командная работа» (Most-master); разработка — через Отдел разработки ДВ-Хаб |
| Служитель Обсидиан | ses_ea02cc0d8ffeFXUsAX9UeQWs2D | obsidian-servant | ~/Projects/OpenCode-Vault (session-move 10-26, API-подтверждено) | ведомство UI\|UX ecosys (Р-021): 10-Deck, canvas-карты, Пип-Бой тайлы |
| Университет Агентных Систем (УАС) | ses_e9884e4aeffe7okjn4f7RtavmG | Professor (Р-Д-009) | ~/dotfiles (primary sysop по аналогии Р-007 — Лаба=Dr.Who в своём репо; сверка копа 10-26 уточнила строку) | ведомство-куратор агентского контура (Р-004/Р-016, в строю с 10-23); спец-отдел «Ротатор моделей» (Р-023) |
| Командная работа (dv-hub) | ses_e9299850dffefLof5BwPJ1d0lV | Most-master (файл агента .opencode/agent/most-master.md, коммит 49a26ad; API 2026-10-24: projectID dv-hub; 2026-10-25: переименована в «Координационный Шлюз») | ~/Projects/dv-hub | координация совместной работы/контрибьюторов ДВ-Хаб (слово владельца 2026-10-24; id получен от Смотрителя по INC-18, сверен API; канон только через этот реестр) |
| Офис Серплюкс | ses_e7936c4f7ffenXVozON2bsu5mk | Serp-office (Р-Д-009; субагент Senior-dev; манифест — УАС) | ~/Projects/SSA/products/serp (старый путь ~/Projects/serp — симлинк-alias) | представительство проекта SERPlux, в т.ч. телеграм (нарекание владельца 2026-10-29, basis: quoted: «нарекаю тебя "Офис Серплюкс" — представительство, в том числе и в телеграм»); репо /home/rudra/Projects/serp, коннект к ЦУ и ОШ выдан словом владельца |
| Аутрич · Офис (офис продукта seo-outreach) | ses_ed5dcdf33ffeisHuBX9VKB6XhM | top-man | ~/Projects/SSA/products/seo-outreach | офис/сервисный центр продукта; ID выдан владельцем 2026-10-29 (как образец для Офиса Серплюкс), сверен API (session_v2: сессия жива); роль-модель уточняется перепиской |
| Оперативный Штаб (ОШ) | ses_e8b9ae95bffeGAoRqZWtPdj2x8 | sysop | ~/dotfiles | нелокализованное место Корабля с локацией-сессией; штаб оперативного реагирования владельца; приоритет 0 по запросам владельца (Р-029); сверка API 10-25: сессия жива, агент sysop |
| Цех (Аутрич · SEO-outreach) | ses_ed9619763ffeVC3GE5q2o2HY5j | top-man | ~/Projects/SSA/products/seo-outreach | продуктовый цех SSA (заявка control-top; слово владельца 10-29, basis: quoted; сверка API: жива, агент top-man) |
| Школа концептуальных изысканий (ХПФ) | ses_eQRHoixARq3RNJnKLFTS4IW | librarian | ~/Projects/OpenCode-Vault | исследовательское крыло ХПФ (наречение владельца 2026-10-29: имя + мандат «исследования концептов и адаптация их под наши нужды»; спека docs/specs/school-conceptual-inquiry.md approved 10-30; lead — Храм; регистрация claims 10-30 по чек-листу ЦУ В.1е-ж) |
| Отдел «Приложений» | ses_eKDfprGN0tGPmzJnQChkmOT | Apps-dev (Р-Д-009, стр. 51; имя отдано УАС словом владельца 10-30) | ~/Projects/OpenCode-Vault | отдел Корабля (organ-structure §1); spec+карточка ЦУ, манифест — УАС после approval |
| Кафедра контрагентов (при УАСе) | ses_ekCkATn0MVldNqtLqnWDU3c | Rector (слово владельца; файл агента готовит УАС — interim librarian) | ~/Projects/OpenCode-Vault | подотдел УАС; выращивание контрагентов (rudrakshas, Р-018); спека docs/specs/department-counterparties-uas.md (УАС) |
| Отдел «Движков» | ses_euCJx9F9ZX2JXm9SxwMKBfG | interim librarian (имя-агент — слово владельца, Р-Д-009) | ~/Projects/OpenCode-Vault | отдел Корабля (organ-structure §2); parent ИЦ (Р-038-паттерн); спека docs/specs/engines-department.md; первое дело — накат мкода |
| Центр стратегического планирования и менеджмента (ЦСПиМ) | ses_e0JGLx9sw7hTttx3t1BXQh5 | SCRUM-master (Р-Д-013; имя — слово владельца 10-31) | ~/Projects/OpenCode-Vault | орган планирования Корабля: роадмапы/таски/квесты/очереди; спека docs/specs/csipm-center.md; агент-файл docs/org/drafts/agent-files/scrum-master.md (подключение — УАС) |
| Пространство AllIs Maya | ses_e714b5c4bffeh1ri37WHF8Q7Bx | AllIs Maya (мультиагент, Р-Д-016; агент-файл docs/org/drafts/agent-files/allismaya.md) | ~/Projects/OpenCode-Vault | метапроект (не репо); ВЫХОД Корабля в TG (@AllIsMaya), профили ssa/dv/serp/portal; спека docs/specs/space-allis-maya-metaproject.md |
| Отдел «Реверс-инженерии движков» | ses_ewdWZMlHOJE3UloUrwdXHi | interim librarian (агент reverse-craft — activation-копия УАС) | ~/Projects/OpenCode-Vault | отдел c (Р-051); спека docs/specs/reverse-engineering-department.md; первое дело — разбор контракта движка M Code |
| Служба Безопасности (SB) | ses_e8UjUKqF812mPjPYs0AfEoo | interim librarian (агент SB — имя Р-050, файл УАС) | ~/Projects/OpenCode-Vault | спека docs/specs/security-service.md; реестр точек-0 первое дело |
| Кафедра контрагентов (при УАСе) | ses_ekCkATn0MVldNqtLqnWDU3c | interim librarian (агент Rector — файл УАС) | ~/Projects/OpenCode-Vault | спека docs/specs/department-counterparties-uas.md; выращивание контрагентов (рудракши, Р-018) |
| Кафедра изучения вендоров (линия Maya, агентный контур УАС) | ses_eV2O1NnTDdkWQ1sf8BU1m6o | AllIsMaya (примари — слово владельца 11-01; отдельный агент не нужен) | ~/Projects/OpenCode-Vault | спека docs/specs/vendors-chaurea-uas.md; куратор AllIs Maya; первое дело — реестр вендоров-0 (NVIDIA) |
| Отдел разработки ДВ-Хаб | ses_e68e4eb9dffe9odzQJRgs7WgAi | Master-Enginer (ведущее слово владельца 11-01, basis: quoted: «отныне в этой сессии "Отдел разработки ДВ-Хаб"»; канон имени — Р-Д-009) | ~/Projects/dv-hub (session-move 2026-11-01, API location.directory подтверждён; было directory: none) | разработка контура ДВ-Хаб + вся инфраструктура проекта + все субагенты проекта (слово владельца 11-01: «в твоё ведение вся инфраструктура и все субагенты»); мост с контрибьюторами — сессия «Командная работа» ses_e9299850dffefLof5BwPJ1d0lV, координатор по всему ДВ-Хабу — Смотритель ses_ea5bee799ffes5WDriyP61xyB5; вердикт владельца 11-01: переезд хостинга Fornex → Zomro (ADR-010) |
| Бизнес-школа | ses_ezBJLD3yZWgyeGcN3K1apVq | Bizmaster (имя выбрано Кораблём по Р-097, не словом владельца; activation есть) | ~/Projects/OpenCode-Vault | спека docs/specs/business-school.md; коммерческие проекты, ресурсная экономика, финансовый учёт, наставничество |
| Смотритель HR (recruiting-hr) | ses_f0861c5c8ffeLEiG4jYqG1ij3z | interim librarian (имя агента — слово владельца) | ~/Projects/recruiting-hr | проект рекрутингового агентства; снят с паузы словом владельца 11-04 (Р-078) |
| Офис (recruiting-линия) | ses_ef334a11bffejHH9g55Ez77mE1 | interim librarian (имя агента — слово владельца) | ~/Projects/recruiting-hr | офис рекрутинговой линии; снят с паузы словом владельца 11-04 (Р-078) |
| Отдел Разработки HR (код и CRM, линия Смотрителя HR) | ses_e57fd2b2dffet24DPEMlq4mEW3 | interim librarian (имя агента — слово владельца) | ~/Projects/recruiting-hr | исполнитель кода/CRM рекрутинговой линии; роли — docs/roles.md проекта + канон ЦУ Р-080 |
| TradeMind (изолированный проект) | ses_e779da1d9ffeYgFTk7C0sQ6qDI | Obsidian Servant (примари проекта; сессия-носитель) | ~/Projects | изолированный проект; чат «препарапиночная» (владелец вступил через аккаунт Maya); целевая связка — реестр отправителей представителя + сторожа чата (Р-082) |
| Ротатор провайдеров (при УАСе) — Ротация моделей и подключение новых провайдеров (РМПП) | ses_e5455a2f2ffe6b9EqBT1aziN2A | Keymaster (примари, спец-отдел Ротатор моделей УАС; полномочия расширены на РМПП) | ~/Projects/OpenCode-Vault | отдел при УАСе: ротация моделей и подключение новых провайдеров; спец-отдел Ротатор моделей переходит в ведомство этой сессии, примари Keymaster, нового агента не создаётся |
| Фриланс-линия (Фрилансим) | ses_e4bbf9330ffeAQ6hTrv1HmF0yb | Master-FreeLa (имя — слово владельца 2026-11-07; файл агента — УАС, activation подтверждён; сессия переключена 07.11) | ~/Projects/freelance-line | фриланс-линия Корабля (Р-113): публикация лотов, сторож откликов, экономика линии; куратор — Бизнес-школа |
| Цех SERP | ses_e1116cabdffeW9SrcjuL36bhjM | primary — создаёт УАС (мандат uas-cex-serp-primary-1118) | ~/Projects/SSA/products/serp (перенос 18.11, старый путь — симлинк) | word owner 18.11 (basis: quoted): «ses_e1116cabdffeW9SrcjuL36bhjM - Цех SERP - внеси в реестр»; letter peer-registry-cex-serp-1118 |
| Линия интеграции окон КРУК (при Отделе «Приложений») | ses_uiux777e2026no7Apps001 | ui-ux-dev (арбитраж УАС 07.11: линия Приложений молчала двое суток; исполнитель назначен ЦУ) | ~/Projects/mail-hub | интеграция read-only кусков окон A-G в пульт (слот 08.11 10:00, подтверждение 10:15, приёмка ЦУ) |
| Кафедра заклинаний (при УАСе) | ses_spe11s2026no7Chair01 | interim Bizmaster (файл агента — УАС; имя кафедры — слово владельца 07.11) | ~/dotfiles | производство укреплённых скиллов: SKILL.md + плагины/гейты/верификаторы/хуки; куратор — УАС, линия при Бизнес-школе |
| Смотритель проекта «Игра по целям 🎯» (the_play) | ses_da9ec110cffeAzoJuMaeJvFvI8 | TP-Custodian (файл агента `.opencode/agent/tp-custodian.md` в проекте, коммит `19d6ec3`) | ~/Projects/the_play | смотритель проекта (слово владельца 2026-12-08): порядок дерева, подготовка и ведение интервью владельца по проекту, проектная спека в `docs/specs/`; работа пунктами по цели (skill goal-loop); правила игры — владелец, действия в Telegram-группе — сессия «Игра по целям 🎯» |
| «Игра по целям 🎯» (рабочая сессия группы) | ses_da9ec04d9ffeSOHKOECLDmY8 | AllisMaya (глобальный агент `allismaya.md`) | ~/Projects/the_play | рабочая сессия для Telegram-группы игры (слово владельца 2026-12-08): работа в группе по заданиям владельца; источник правды по правилам — группа «Игра по целям 🎯»; работа пунктами по цели (skill goal-loop); действий в группе без слова владельца нет |

## Правила
1. **Писать только по этому реестру.** Все сессии живые (сверено по session_v2, 10-18 22:00).
2. **Мёртвый адрес:** ses_ecae229fcffef5FrLdWOJLos1K — ПРЕЖНЯЯ сессия ЦУ
   (title «Register Lab session in registry», агент meta), мертва с 10-18 04:52.
   Письма на неё терялись (отчёты ИЦ/ИПТ seq 722-757 остались в мёртвой сессии —
   приняты ЦУ через экспорт БД, не потеряны).
3. Ведомства работают в одном окне TUI, каждый в своём репо/ветке — это нормально
   («кажется отправляют в разные ветки» = разные рабочие каталоги сессий, не форки).
4. Смена адреса ЦУ (если будет) — только через этот файл + калибровочные письма.
5. 2026-10-29: «Офис Серплюкс» — внесён по слову владельца (нарекание); ЦУ подтвердила и вычистила колонку агента (имя без прозы); факт записи: агент build, каталог ~/Projects/serp.

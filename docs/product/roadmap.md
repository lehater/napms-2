# NAPMS 2.0 — Product Roadmap

**Назначение:** последовательность проверяемых продуктовых результатов, независимая от постоянной [Capability Map](capability-map.md) и технического [SDLC Roadmap](../engineering/sdlc-improvement-roadmap.md). **Актуализировано:** 2026-12-16. **Сроки и даты релизов:** не назначены.

## Product Vision

Каноническое долгосрочное видение, пользователи, потребности и концептуальные границы: [NAPMS-2 — Product Vision](vision.md). Roadmap определяет последовательность поставок, а не дублирует видение.

## Границы поставки

**Исторически принятая граница MVP:** локальный React → FastAPI → SQLite, серверная авторизация, авторизованный просмотр и экспорт JSON/CSV со статусом READY/INCOMPLETE и единым моментом оценки. **За границей этого MVP:** production IAM, deployment в production, автоматическая настройка firewall, network reconciliation и операционный мониторинг; включение этих направлений требует отдельного решения.

**Ближайшее направление (2026-12-01):** практически полезный работающий продукт; достаточный backend и HTTP API могут составлять ближайший проверяемый срез без обязательного полноценного frontend. Серверная авторизация, сохранение предметных инвариантов и реальная сквозная проверка обязательны. Это не переоценка исторической поставки и не выбор конкретного нового среза: ближайшие цели и объём поставки определяются отдельно; приоритеты дальнейшего продуктового проектирования зафиксированы ниже (2026-12-14) и не требуют оценки покрытия реализации.

## Product design priorities — 2026-12-14

**Status:** ACCEPTED — owner decision on the sequence of further product design, not an implementation plan, delivery commitment or release scope. Based on the [accepted Capability Map](capability-map.md), [Product Goals](goals.md) and [operational scenarios](operational-scenarios.md). This decision does not require an AS-IS implementation assessment. Prior delivery history below remains historical; any later implementation planning will be a separate decision.

**Selection rationale:** prioritize independently useful user outcomes, limited dependency on other capabilities, reuse across later scenarios and ability to validate the product result. Favor a coherent bounded slice over complete elaboration of each catalogue or capability in identifier order. Product value and relative effort are qualitative hypotheses, not measured market demand or effort estimates.

| Priority | Design focus | Intended product result |
|---|---|---|
| 1 — bounded target modeling completed | CAP-12 Communication Set Management; CAP-06 Connectivity Data Management as its enabling counterpart | Communication Set Workbench: obtain, normalize, transform, compare and export semantic communication sets without requiring resource, application or process recognition. Supports PG-10, PG-04 and OS-05. |
| 2 — next direction | CAP-09 Enforcement Applicability, CAP-05 Required Policy Generation, using CAP-06 and CAP-12 | Device-scoped policy and semantic reconciliation with configured coverage; distinguish uncertainty, missing and excess coverage. Supports PG-07 and OS-07. |
| 3 — subsequent direction | CAP-07 Connectivity Recognition and Enrichment, CAP-08 Connectivity Analysis | Explain purpose, authorization, criticality and consequences; investigate and report on connectivity using relevant catalogue and governance knowledge. Supports PG-09, PG-05 and OS-06. |
| As needed | CAP-01, CAP-02, CAP-03, CAP-04, CAP-13, CAP-11 | Develop the relevant parts of catalogue, authorization, scoped authority and accountability responsibilities when required by the selected product result. |

**Current design state (2026-12-16):** the independent Communication Set Workbench has an accepted bounded target [Functional Model](../system/functional-model.md), [Domain Model](../domain.md), [Use Case Model](../system/use-cases.md) and [System Requirements](../system/workbench-requirements.md), integrated through PRs [#207](https://github.com/lehater/napms-2/pull/207), [#208](https://github.com/lehater/napms-2/pull/208), [#210](https://github.com/lehater/napms-2/pull/210) and [#211](https://github.com/lehater/napms-2/pull/211). This establishes a target modeling baseline, not implementation acceptance or delivery scope.

**Agreed continuation:** the next bounded modeling outcome is the Domain-assisted Workbench, including reconciliation of Roadmap/Goals alignment and W10, early actor-goal identification, and selective reconciliation of the relevant System Context as recorded in [PR #212](https://github.com/lehater/napms-2/pull/212) and the [SDLC method trial](../engineering/sdlc-improvement-roadmap.md). This is a focused modeling continuation, not a replacement of the accepted general design priorities above, a new capability decision or implementation planning. Resolve remaining concrete format/support, authority/audit and operating-profile decisions at the relevant consumer; see [System Requirements](../system/workbench-requirements.md).

**Initial CAP-12 design decisions:** explicitly saved named normalized snapshots, retrieval and reuse, and independent semantic transformations. Managed version history and automatic intermediate saving are outside the initial scope. Comments, links to input snapshots and transformation history are optional enhancements, not prerequisites; source-evidence context and semantic limitations remain distinct from optional transformation lineage. External-format conversion belongs to CAP-06.10, outside CAP-12. Technical hypotheses and experiments are recorded separately in [research PR #205](https://github.com/lehater/napms-2/pull/205); no dependency or architecture selection is implied.

**CAP-06 design boundaries:** reusable source registration, repeated or one-off acquisition and retention, data-type-specific normalization, and external representation are distinct responsibilities. Enforcement device identity remains with CAP-09.01. Communication sets are only one of the normalized data types; routing and interface evidence support later applicability analysis. The initial Communication Set Workbench needs only the applicable subset of these target capabilities. Automated scheduled collection is not assumed for the initial increment; exact delivery scope remains for subsequent planning.

**Boundaries:** preserve source evidence and provenance; keep configured permits, observed traffic, proposals and authorizations distinct; normalization and set operations must expose unsupported or incomparable semantics. Recognition is not a prerequisite for technical set manipulation. No concrete device configuration patches or execution. Scoped authority and attributable history are cross-cutting constraints where applicable, not optional safety requirements deferred by this priority order.

The next directions are guiding priorities, subject to revision when design analysis reveals a dependency or a stronger product outcome. Do not assign dates, implementation tasks, release scope or delivery estimates from this section. No change to Capability Map hierarchy, accepted system requirements or existing implementation is implied.

## Этапы и результаты

**Исторические ссылки на capabilities:** в таблице ниже сохранены коды `Cxx` и смысл прежней карты, действовавшей при планировании этих этапов (см. [предыдущую карту](https://github.com/lehater/napms-2/blob/83bc977e150a2da1b474ecf2d2c5becc4e6c2772/docs/product/capability-map.md)). Для сопоставления с текущими `CAP-*` используйте раздел исторических ссылок [Capability Map](capability-map.md#identity-and-historical-references). Исторические результаты и объём поставки не означают полного покрытия расширенных capabilities и не пересматриваются при смене кодировки.

| Этап | Проверяемый продуктовый результат | Capabilities (legacy) | Статус / подтверждения |
|---|---|---|---|
| **R0 · Локальное ядро** | AccessRequest → PENDING → ALLOWED/DENIED → один canonical PolicyRule → scoped JSON/CSV | C12, C14–C16, C18 | Реализовано в [PR #5](https://github.com/lehater/napms-2/pull/5), затем расширено [PR #55](https://github.com/lehater/napms-2/pull/55). Исторический локальный срез |
| **R1 · Реальный сквозной MVP** | Созданные пользователем Resource/Endpoint, Profile/Component/Interaction/Deployment, BusinessProcess/Need → выбор участников → Request → Decision → Rule → выбранный и текущий policy export | C01–C02, C05–C10, C12–C16, C18 | Реализация объединена в main ([#44](https://github.com/lehater/napms-2/pull/44), [#51](https://github.com/lehater/napms-2/pull/51), [#55](https://github.com/lehater/napms-2/pull/55), [#65](https://github.com/lehater/napms-2/pull/65), [#67](https://github.com/lehater/napms-2/pull/67)). Владелец принял результат [в PR #55](https://github.com/lehater/napms-2/pull/55#issuecomment-6864315294); Issues [#36](https://github.com/lehater/napms-2/issues/36) и [#37](https://github.com/lehater/napms-2/issues/37) закрыты как completed; текущее состояние связей Project #6 проверяется отдельно |
| **После MVP · Неблокирующие улучшения** | Адресные UX/семантические правки по подтверждённой ценности | C07 и связанные функции | Исторические PR [#73](https://github.com/lehater/napms-2/pull/73)/[#78](https://github.com/lehater/napms-2/pull/78) интегрированы через [#79](https://github.com/lehater/napms-2/pull/79); остаточная приёмка — [#75](https://github.com/lehater/napms-2/issues/75). Историческая Issue #72 удалена (API 410); [#71](https://github.com/lehater/napms-2/issues/71) — retry Request Detail. Ни одна не считается автоматическим блокером R1 |
| **D · Product Discovery** | Проверка ценности, пользователей, сценариев и границ для ещё не принятых возможностей | C03, C04, C11, C17, C19–C25, C35–C38 | Кандидаты без сроков, Epics и обязательств реализации. Вход — [User Journeys](../research/user-journeys.md) J03/J05/J06/J08 |
| **O · Вне текущего плана** | Потенциальная цепочка target policy → provider configuration → сравнение → изменение → независимая проверка | C26–C34 | Не создавать обязательств до отдельного Product Discovery и решения владельца |

**R1 включает ранее предлагавшийся R2 (просмотр/экспорт и завершающая приёмка)**: это один проверяемый результат, а не два искусственных релиза. Доставка и формальное закрытие Issues — разные аспекты. Завершённые PR не дают права объявлять продукт production-ready.

## Исторический пилотный Epic для Project #6

План пилота сохранён для трассируемости; [Issue #74](https://github.com/lehater/napms-2/issues/74) закрыта как completed. Issues #64/#37/#36 также закрыты как completed. Действия в таблице ниже — исторические намерения, а не текущие поручения; текущие нативные связи и поля Project здесь не проверялись.

**Рабочее название:** `Epic: REAL business-to-policy journey`.

**Outcome:** реальный сквозной путь от созданного бизнес-контекста и Need до авторизованного решения, конкретного PolicyRule и JSON/CSV экспорта, без подмены MOCK, с сохранением данных и действующими серверными grants.

| Существующая Issue | Delivery evidence | Действие в пилоте |
|---|---|---|
| [#64](https://github.com/lehater/napms-2/issues/64) — Application/Deployment каталоги | [PR #65](https://github.com/lehater/napms-2/pull/65) merged | Подключить завершённой sub-issue |
| [#37](https://github.com/lehater/napms-2/issues/37) — business-to-request read path | [PR #38](https://github.com/lehater/napms-2/pull/38), [#51](https://github.com/lehater/napms-2/pull/51), [#55](https://github.com/lehater/napms-2/pull/55) merged | Зафиксировать свидетельства и owner acceptance, затем закрыть как выполненную |
| [#36](https://github.com/lehater/napms-2/issues/36) — Rule detail/export | [PR #55](https://github.com/lehater/napms-2/pull/55) merged; [PR #56](https://github.com/lehater/napms-2/pull/56) спецификация | Зафиксировать свидетельства и owner acceptance, затем закрыть как выполненную |

**Не включать автоматически:** #72 (развитие source-port semantics), #71 (UX recovery), #10/#57 (SDLC/Harness), #74 (само проектное управление). Не создавать новых feature-Issues, чтобы объяснить уже доставленные PR.

**Условия закрытия Epic:** подтверждены ссылки на реализацию и принятые критерии всех трёх sub-issues; владелец принимает родительский результат; проверена работа существующих GitHub Project workflows. Прогресс sub-issues — показатель выполнения работ, не процент продуктовой готовности.

## Правила управления в GitHub

- [Project #6](https://github.com/users/lehater/projects/6) — **единый обзор**; репозиторий хранит продуктовую модель, Issues — изменяемые планы работ, PR — свидетельство доставки.
- Capability ≠ Epic: одна capability может развиваться несколькими срезами; один Epic объединяет конкретный ограниченный результат.
- Использовать уже существующие `Status`, Parent/Sub-issues, `Sub-issues progress`, `Linked pull requests`; **не** создавать собственную систему отслеживания.
- Политика [.ai/workflow.yaml](../../.ai/workflow.yaml) уже определяет `Workstream`; проверять живые поля и значения Project перед операциями, не смешивать с `Epic/Task/Bug`.
- Не задавать выдуманные даты/Story Points. Без дат Roadmap лучше показывать табличным представлением, не фиктивной timeline.
- Исторический пилот [Issue #74](https://github.com/lehater/napms-2/issues/74) завершён; не повторять его автоматически. Для дальнейших операций применять актуальную workflow policy и проверять живые данные GitHub.

## Источники

- [Product basis](../product.md), [Domain model](../domain.md), [First slice](../first-slice.md)
- [Capability Map](capability-map.md), [Capability Inventory](../research/product-capability-inventory.md), [User Journeys](../research/user-journeys.md)
- [Issue #74](https://github.com/lehater/napms-2/issues/74) — план и контроль изменений Project #6

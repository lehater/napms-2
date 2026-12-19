# NAPMS 2.0 — Product Roadmap

**Назначение:** последовательность проверяемых продуктовых результатов, независимая от постоянной [Capability Map](capability-map.md) и технического [SDLC Roadmap](../engineering/sdlc-improvement-roadmap.md). **Актуализировано:** 2026-12-18. **Сроки и даты релизов:** не назначены.

## Product Vision

Каноническое долгосрочное видение, пользователи, потребности и концептуальные границы: [NAPMS-2 — Product Vision](vision.md). Roadmap определяет последовательность поставок, а не дублирует видение.

## Границы поставки

**Исторически принятая граница MVP:** локальный React → FastAPI → SQLite, серверная авторизация, авторизованный просмотр и экспорт JSON/CSV со статусом READY/INCOMPLETE и единым моментом оценки. **За границей этого MVP:** production IAM, deployment в production, автоматическая настройка firewall, network reconciliation и операционный мониторинг; включение этих направлений требует отдельного решения.

**Ближайшее направление (2026-12-01):** практически полезный работающий продукт; достаточный backend и HTTP API могут составлять ближайший проверяемый срез без обязательного полноценного frontend. Серверная авторизация, сохранение предметных инвариантов и реальная сквозная проверка обязательны. Это не переоценка исторической поставки и не выбор конкретного нового среза: ближайшие цели и объём поставки определяются отдельно; приоритеты дальнейшего продуктового проектирования актуализированы ниже (2026-12-16) и не требуют оценки покрытия реализации.

## Proposed delivery — first Workbench pilot

**Status: PROPOSED for review.** This delivery selection does not reconcile the historical status labels below; see [PR #222](https://github.com/lehater/napms-2/pull/222). Its target basis is the independent Workbench baseline and the owner-accepted comparison semantics in [PR #221](https://github.com/lehater/napms-2/pull/221). It does not change those semantics or existing OpenSpec obligations.

1. **Technical checkpoint:** compare two directly supplied normalized Communication Sets, inspect exact A-only / both / B-only coverage and source membership, save the comparison, and retrieve it as the submitting operator through the authorized API.
2. **First pilot:** complete that same path in one REAL Workbench view, with a reproducible browser journey and an owner walkthrough using synthetic data.
3. **Subsequent outcome, not a pilot dependency:** select one operationally useful input format and extend comparison to eligible catalogue data. Selection of the format and detailed delivery scope remain separate. The first pilot does not include shared results, separately reusable subsets, coverage expectations or dedicated relation findings beyond A/B membership.

See the [Workbench design](../architecture/workbench-comparison.md) and [comparison view](../ux/workbench-comparison.md). No dates, production deployment, firewall actions or complete target-model coverage are implied.

### Strategy and staged delivery

**Strategy:** prove one useful end-to-end workflow on the existing local stack before broadening inputs, domain integration or UI. Core exactness is the main technical risk; test it before committing to a representation. The first release is operator-usable, not just an API checkpoint. Keep the approved target model as direction and select only the obligations needed for each delivery increment. Use realistic synthetic artifacts to test semantic correctness and whether the operator can answer a concrete question without manual row-by-row comparison. They provide evidence about this scenario, not proof of adoption, savings on real work, or representative production size. Confirm those separately when choosing the next increment; access to real input artifacts is not a pilot dependency. No production deployment, firewall action, or broad multi-operator authorization in this plan.

| Stage | Work and authoritative artifact | Exit evidence / decision |
| --- | --- | --- |
| **D0 · Confirm delivery baseline** | Record the agreed first outcome and explicit deferrals here. Use the independent Workbench baseline and accepted #221 semantics. Keep #222 as a separate status correction, not a feature dependency. | A concrete operator question and expected answer on synthetic A/B data (for example, what changed between two versions of an access list and which fragments explain it). State how the inputs were prepared; accepted target, proposed delivery and implementation remain distinguishable. |
| **D1 · Close implementation design** | Specify typed joint coverage, contributor evidence, save/reopen, authorized API and REAL view. Link the proposed [OpenSpec change](../../openspec/changes/add-workbench-comparison-pilot/proposal.md). Use the same dense synthetic case to walk through one disposable preview or annotated wireframe of the comparison and source drill-down; this is not a REAL route or product implementation. | The operator can locate the relevant difference and explain its source in the preview; record material friction. Architecture, UI, API and examples agree with the D2 result before task admission. |
| **D2 · Select comparison approach** | Run a bounded technical spike in an isolated checkout. Try the exact interval-partition candidate against a small independently enumerated oracle and representative sparse, overlapping and dense synthetic cases. Reuse [algebra research](../system/research/communication-set-algebra.md) and its shortlist only if the initial candidate cannot justify exactness or manageable materialization. Record input profile, elapsed time, memory where observable, output size, and explicit failure behavior. | Select an algorithm/representation and justify any dependency, or stop the spike with a specific counterexample or measured limit and escalate the trade-off; do not extend the experiment indefinitely. Verify coverage and all contributor memberships; record the chosen approach and bounded operating envelope in the architecture, with a link to the evidence. No arbitrary SLA or new production code from the spike. |
| **D3 · Admit one API task** | Use the existing GitHub Project and OpenSpec workflow; check for prior work and actual native fields/relationships. Perform one independent pass over the completed documentation and spike disposition before owner acceptance. | The API task has an approved narrow outcome, exact acceptance cases, required dependencies resolved, and a verified Ready contract. No unmade algorithm choice is handed to the implementer. |
| **D4 · Deliver the API checkpoint** | Implement admission, comparison, explicit save/reopen and authority using the existing FastAPI/SQLite runtime. Run targeted checks. Keep this as an evidence checkpoint, not a mandatory separate release or PR. Separate implementation PRs only when doing so isolates a real risk or reduces review cost; apply repository checks and independent review to any PR before integration. | Exact synthetic witnesses and scoped save/reopen pass; failures are not reported as empty results. This is technical evidence, not the user-facing pilot. |
| **D5 · Deliver the local operator pilot** | Render and integrate the agreed REAL comparison workspace using existing components. Run the real-backend browser scenario; review the actual desktop render and let the owner try the same journey without a click script. | The owner can find an exclusive result, inspect its sources, save and reopen it. Record verification, independent review and acceptance in the existing PR workflow before integration. |
| **D6 · Select the next useful increment** | Use pilot evidence to decide which gap limits reuse first: a concrete operational input format or a bounded catalogue comparison. Keep both as potential follow-ons; do not bundle them by default. Link the selected outcome here. | A justified next outcome, with its own inputs and acceptance criteria. No implied delivery of the full target or dates. |

After D0, the early interaction preview in D1 and the exactness experiment in D2 can run independently on the same fixtures, then converge before D3. The preview tests comprehension, the experiment tests semantics and materialization, D4 checks the API, and D5 verifies the integrated owner journey. These are different kinds of evidence, not four approvals of the same work. Use established local or cloud tools for deterministic checks. Batch review around coherent outcomes, not formatting edits, without waiving repository review and acceptance. If a necessary choice changes scope, semantic guarantees, or the user's delivery commitments, expose evidence, alternatives and a recommendation rather than silently making it.

### Ownership and source of truth

The **product owner** selects the useful outcome and approves material scope/quality trade-offs. The **coordinator** develops and maintains this delivery plan, connects decisions to evidence, and prepares issue admission with engineering input; the owner does not have to decompose every task. Architecture owns durable technical choices, OpenSpec owns the proposed observable contract, and GitHub Issues/Project own execution order and status. Reviewers challenge the evidence independently; they do not choose product scope. Do not copy the same task lists or requirements into this Roadmap.

## Product design priorities — aligned 2026-12-16

**Status:** ACCEPTED product-design direction. The 2026-12-14 independent-first sequencing was superseded for the next modeling outcome by the owner-confirmed integrated Workbench priority (see [Use Cases — product priority](../system/use-cases.md#workbench-product-priority--owner-confirmed-need-and-direction) and [PR #212 handoff](https://github.com/lehater/napms-2/pull/212#issuecomment-7756596906)). This is not a release, implementation or architecture commitment.

| Sequence | Product outcome | Capability contributions and boundary |
|---|---|---|
| Completed target modeling | Independent Communication Set Workbench | CAP-06.07–06.10 / CAP-12.01–12.02; accepted FM/DM/15 UCs/121 target SRs in PRs #207/#208/#210/#211. Not implemented or released by this acceptance. |
| Completed target modeling | **Domain-assisted Communication Set Workbench**: compare communication artifacts with one another or with domain data using common source-preserving sectorization; inspect partial and multiple correspondences, optionally retain a manual domain link, save results and continue independent set operations (accepted refinement in [PR #221](https://github.com/lehater/napms-2/pull/221)). The Workbench consumes catalogue contents but does not manage catalogue maintenance. | CAP-07 recognition using CAP-01/02 knowledge; CAP-06/12 remain responsible for source semantics and set operations; CAP-11/13 applicable cross-cutting constraints. CAP-05/08/09 only for justified actor goals. |
| Later, separately selected outcomes | Device applicability, required/configured policy reconciliation and broader explanation/impact analysis | CAP-05/09 and CAP-08 as justified by PG-07/09 and OS-06/07; no automatic dependency or date. |
| As needed | Catalogue, needs, authorization and accountability support | CAP-01/02/03/04/11/13 according to selected actor goals and accepted authority boundaries, not complete catalogue population. |

**Product alignment boundary:** OS-05 and PG-10 guide the integrated outcome; PG-09 supplies relevant explanation context but does not mandate full justification, criticality or impact assessment in this slice. Full, partial, multiple or absent matches remain distinguishable. Matching is a tool for comparing supplied data, not for establishing real-world facts, approving traffic or creating missing catalogue links. Independent processing remains available without domain matching. The accepted refinement retains both operands' partition membership in their applicable scopes and keeps current catalogue-candidate search separate from saved geometry and manual link selection. For this Workbench outcome, catalogue contents are inputs rather than objects of quality assessment. The Workbench does not assess or guarantee their accuracy, completeness, timeliness or correspondence to real-world resources, and does not manage catalogue maintenance or catalogue-object lifecycle. Those remain with the existing catalogue capabilities and their applicable authority. The UC-07/16 comparison refinement, UC-17 outcome consolidation into UC-06, and corresponding functional/domain model and target requirements are accepted and integrated through [PR #221](https://github.com/lehater/napms-2/pull/221) with an explicit [owner acceptance and review exception](https://github.com/lehater/napms-2/pull/221#issuecomment-7796780784).

**Current continuation (2026-12-18):** use the accepted Workbench target baseline ([Use Cases](../system/use-cases.md), [Functional Model](../system/functional-model.md), [Domain Model](../domain.md), [Workbench Requirements](../system/workbench-requirements.md)). The next bounded planning/design outcome has not been selected. Identify the next useful outcome for owner selection, considering the unresolved delivery scope and operational format/operating-profile decisions in the requirements, and the later product directions above. Reconcile only the System Context relevant to that outcome. Do not reopen #221 review or infer an implementation commitment. For unfinished work use the relevant live PR or Issue; for the accepted product direction start here.

**Historical sequence:** The 2026-12-14 accepted priority order placed CAP-09/05 next and CAP-07/08 after it. That historical decision and its completed independent CAP-06/12 result remain traceable in Git history; its forward sequence is superseded by the accepted integrated Workbench direction. Historical MVP/delivery records below are unchanged.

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

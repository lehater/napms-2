# Capability Assessment — методологическое исследование

- Статус: **RESEARCH / PROPOSED**
- Предлагаемый контракт: v0.1
- Дата: 2026-12-01
- Целевая карта и NAPMS-2: [main @ d17daf4796bf1c5ab1522f7beb68cde82ebb75f9](https://github.com/lehater/napms-2/blob/d17daf4796bf1c5ab1522f7beb68cde82ebb75f9/docs/product/capability-map.md), [PR #185](https://github.com/lehater/napms-2/pull/185), 11 L1 / 39 L2.
- NAPMS-1: исторический срез [42481577fab7f795cf3a2118b7b6f1c3c075d066](https://github.com/lehater/napms/tree/42481577fab7f795cf3a2118b7b6f1c3c075d066), совпадает с базой прежнего исследования; не утверждение о всех когда-либо эксплуатировавшихся версиях.

## 1. Назначение и исходное состояние

Capability Assessment устанавливает, какая часть ответственности каждой целевой способности подтверждается фактическим поведением выбранной версии продукта, какие разрывы установлены и какие аспекты остаются неопределёнными. Это AS-IS относительно принятой карты, а не новый target, оценка трудоёмкости, решение о релизе или сертификат пригодности к эксплуатации.

Проверены AGENTS.md, Engineering Profile, контракты Vision и Map, целевые документы, Roadmap, Domain, workflow policy, существующие исследования и выбранные OpenSpec/свидетельства реализации. PR #185 merged, merge SHA совпадает с main. Текстовая маркировка PROPOSED в принятых Vision/Map сохранилась; факт принятия установлен по owner acceptance в PR #185. Редакционное исправление вне этой задачи.

| Существующий артефакт | Повторное использование |
|---|---|
| [Engineering Profile](../README.md), [Vision contract](../contracts/product-vision.md), [Map contract](../contracts/capability-map.md) | Ответственность и границы результата |
| [Vision](../../docs/product/vision.md), [Capability Map](../../docs/product/capability-map.md) | Канонический смысл и stable IDs |
| [Historical capability inventory](../../docs/research/product-capability-inventory.md) | Индекс свидетельств, прежние 38 capabilities, зафиксированные ревизии |
| [Requirements traceability](../../docs/research/product-requirements-traceability.md), [User journeys](../../docs/research/user-journeys.md) | Поиск требований и наблюдаемых сценариев, не доказательство реализации |
| [Roadmap](../../docs/product/roadmap.md), [Domain](../../docs/domain.md), [First slice](../../docs/first-slice.md) | Принятые ограничения, исторические поставки и предметные инварианты |
| OpenSpec, код, тесты, evidence, PR | Проверка конкретного поведения и применимости к baseline |

Существующий inventory не следует переписывать как будто прежние статусы относились к новой карте. Сохранить его историческую ответственность; новый assessment должен быть единственным актуальным AS-IS представлением, ссылающимся на старый корпус. При утверждении контракта предложить один документ docs/product/capability-assessment.md (путь пока не канонизирован). Не копировать в него полные определения capabilities, исходные требования или исторический корпус.

Поиск Issues по capability assessment и capability, открытых Issues и PR, а также веток не выявил отдельной задачи/PR с этим результатом. [#80](https://github.com/lehater/napms-2/issues/80) описывает прежнюю L1–L3 структуру в Project #6, а не доказательную AS-IS оценку. Не изменять её и не создавать новую иерархию или Issue в рамках исследования. Project fields/native blockers не проверены (нет доступного Project API); статус Ready/Running не заявляется. Исследование непосредственно поручено владельцем, результат фиксируется Draft PR.

## 2. Методологические основания

| Первоисточник | Применимая идея | Ограничение переноса |
|---|---|---|
| The Open Group, [Understanding the TOGAF Standard](https://help.opengroup.org/hc/en-us/articles/32726995273362-Understanding-the-TOGAF-Standard), [TOGAF / ArchiMate complementarity](https://help.opengroup.org/hc/en-us/articles/32115987894930-How-the-ArchiMate-Language-and-the-TOGAF-Standard-Complement-Each-Other) | Различение состояния, архитектурного анализа, gap и migration planning | Enterprise Architecture не эквивалентна оценке реализации ПО. Не вводить ADM как обязательный процесс, архитектурную зрелость или work packages в assessment |
| Business Architecture Guild, [BIZBOK Domain 5](https://learning.businessarchitectureguild.org/products/domain-5-business-architecture-business-performance-analysis), [Integrating Metrics into Business Architecture for Evidence-Based Strategy Execution, July 2026, pp. 3–4](https://cdn.ymaws.com/www.businessarchitectureguild.org/resource/resmgr/whitepapers/business_metrics_whitepaper_.pdf#page=3) | Различные измерения покрытия, эффективности, влияния и автоматизации. Heat map может представить оценку, не является её основанием | Организационная capability и продуктовая capability имеют разные носители; не оценивать эффективность бизнеса, автоматизацию или зрелость без отдельной цели и измерений |
| The Open Group ArchiMate community, [ArchiMate 101](https://archimate-community.pages.opengroup.org/workgroups/archimate-101/), и официальное сопоставление TOGAF/ArchiMate выше | Представления для разных потребителей; отличать способность, реализацию, состояние и gap; анализ расхождений служит принятию решений | Не требуется ArchiMate-репозиторий, диаграмма или обязательная нотация; Markdown достаточно |
| SEBoK, [System Verification](https://sebokwiki.org/wiki/System_Verification), [System Validation](https://sebokwiki.org/wiki/System_Validation) | Проверяемый объект, критерий сравнения, метод, фактический результат; проверка и пригодность для intended use различаются; оценка может быть итерационной | Assessment на уровне capabilities не заменяет полную verification/validation по требованиям. Принятый тест ограниченного среза не доказывает всю target capability |

Официальные публичные публикации проверены 2026-12-01. Полный текст TOGAF/ArchiMate на pubs.opengroup.org перенаправляет на SSO; полная глава BIZBOK закрыта регистрацией. Использованы доступные материалы организаций-разработчиков, включая публичную публикацию Guild, а не заявление о нормативном соответствии всему стандарту. Конкретная схема статусов, правила агрегации и формат ниже — tailoring NAPMS-2, а не заимствованная нормативная шкала.

## 3. Предлагаемый минимальный контракт v0.1

### Ответственность и границы

Вход: принятая Capability Map (SHA), Vision и scope; идентифицированные версии N1/N2, профили исполнения, доступные свидетельства, действующие обязательства OpenSpec. Выход: один читаемый Markdown assessment, две независимые оценки для каждого ID, подтверждённая часть ответственности, установленные разрывы, неизвестное и свидетельства. Потребители: владелец, product planning, системный аналитик, архитектор, исполнитель последующих проверок.

Единица оценки — (capability ID по конкретной версии карты, система, версия/профиль). Оценка относится к полному актуальному описанию capability, а не к прежнему одноимённому ID или выбранному MVP. Ограничения конкретной реализации/контекста сохраняются в записи. N1 и N2 не усредняются и не дополняют друг друга. Для N1 полезный предметный опыт можно указать рядом с оценкой; это не adoption решения или обязательство переноса.

Gap Analysis в смысле сопоставления с полной картой уже начинается здесь: установленное непокрытие отделено от неизвестного. После выбора ближайшего Target State planning выделяет только относящиеся к нему gaps, зависимости и риски и формирует Roadmap. Не требуется второй полный каталог разрывов, не нужно считать все gaps дефектами действующего среза.

### Статусы покрытия

| Статус | Условие |
|---|---|
| FULL | Все существенные аспекты ответственности покрыты достаточными согласованными свидетельствами наблюдаемого поведения в указанной версии/контексте; нет материальных непокрытых или неизвестных аспектов |
| PARTIAL | Подтверждена существенная часть целевого результата; оставшаяся ответственность содержит установленный gap и/или материальное неизвестное |
| ABSENT | Достаточное положительное свидетельство отсутствия способности в указанном baseline и контексте; покрытых аспектов нет; нельзя выводить из неудачного поиска |
| UNKNOWN | Исследование выполнено, но недостаточно свидетельств даже для подтверждения существенной части результата либо для вывода об отсутствии |

Не оценённые записи не получают UNKNOWN автоматически: в незавершённой работе явно «not assessed» (метаданные полноты работы, не статус реализации). FULL относится только к полной ответственности, а не к выполненному subset; PARTIAL с неизвестным остатком не утверждает, что остаток точно отсутствует. ABSENT требует обоснованного охвата проверки (например, явная граница поддерживаемого профиля плюс исчерпывающая проверка его поверхностей реализации); отказ одного сценария или отсутствие endpoint не доказывают отсутствие всей capability. Конфликт свидетельств описать: не повышать статус до FULL; при подтверждённом непротиворечивом subset допустим PARTIAL, иначе UNKNOWN. Никаких процентов, баллов и NOT APPLICABLE для исключения целевых capabilities из сравнения.

### Минимальная запись

В заголовке документа: SHA карты, baseline каждой системы и профиль/ограничения, дата и метод исследования. В общей Markdown-таблице: ID | N1 | N2, где каждая ячейка содержит статус и ссылку на краткое обоснование (или непосредственно обоснование). Развёрнутая запись при необходимости:

- Confirmed: конкретный наблюдаемый результат и его границы.
- Gap: установленные отсутствующие/неполные аспекты; если не доказаны — «не установлены», а не «нет разрывов».
- Unknown: материальные непроверенные аспекты или конфликт; какой источник/проверка может разрешить неопределённость.
- Evidence: точная ссылка на SHA/путь, тест/сценарий/фрагмент, вид проверки, результат, дата или run (если доступен), версия свидетельства и исследуемая версия; объяснение применимости при несовпадении.
- Historical lesson (N1, опционально): релевантная семантика, сценарий, ограничения; не перенос кода.

Полнота таблицы после полного assessment: 50 ID, каждый оценён для обеих систем или явно UNKNOWN после достаточного для текущей глубины поиска. Нет новой системы хранения evidence: ссылки на существующие tests/CI/PR/artifacts; нет обязательной YAML, автоматических расчётов, специального Skill или отдельного issue на capability.

### Правила доказательности

Спецификация и исследовательский документ — критерий/источник гипотезы; PR, закрытый Issue, endpoint, класс или отдельный тест — указатель к проверке, не достаточное основание сами по себе. Сопоставлять ожидаемое поведение (включая значимые отрицательные сценарии и инварианты) и наблюдаемый результат. Допустимы осмысленная инспекция полного исполнимого пути, существующие тестовые результаты на известном SHA, CI, воспроизводимый smoke или эксплуатационное свидетельство. Для статической инспекции назвать конкретное утверждение и ограничения; тестовый исходник без результата запуска подтверждает наличие теста и ожидаемые assertions, но не прохождение. Исторический проход CI подтверждает только свой SHA; применимость к новому SHA обосновывается повторной проверкой соответствующего пути/изменений, иначе явно ограничивается. Owner testimony подтверждает опыт и ценность в названных условиях, но не автоматически все аспекты текущей карты. При недостатке данных не выдумывать уверенность.

Отдельные измерения: покрытие — статус; доказательная обоснованность — конкретные evidence и границы вывода (не независимый числовой рейтинг); эксплуатационная пригодность — контекст использования, доказательства/ограничения, отдельная validation при принятии инкремента; зрелость — вне v0.1, поскольку нет согласованной измеримой цели. Если пригодность или масштаб значимы для интерпретации, указать в notes (local demo, production not assessed и т.п.). FULL не означает production-ready. Доказанная работоспособность read-only среза не зависит от C33.

### Родительские capabilities L1

Оценивать L2 первично; L1 выводить качественно по детям и собственной интегральной ответственности, отдельно для N1/N2. Все дети FULL + подтверждены существенные взаимодействия/составной результат + нет непокрытого родительского смысла => FULL. Все дети ABSENT + доказано отсутствие самостоятельного результата родителя => ABSENT. Если подтверждён существенный результат/аспект родителя, но остаётся gap/unknown, => PARTIAL; если достаточного свидетельства даже существенной части нет и отсутствие не доказано => UNKNOWN. При all FULL, но неподтверждённой интеграции — PARTIAL, если дочерние результаты покрывают существенную часть родительской ответственности; иначе UNKNOWN. При смеси ABSENT/UNKNOWN без подтверждённого положительного результата — UNKNOWN с явными установленными gaps. Если выявлена непокрытая декомпозицией существенная ответственность, фиксировать вопрос к Map, не исправлять карту без owner decision. Не считать среднее, не использовать число дочерних возможностей как процент готовности. В pilot L1 не оценивается фактически, поскольку остальные дети не исследованы; проверка правила на контрольных наборах ниже.

### Критерии качества (для независимого review)

| Severity | Проверка |
|---|---|
| P0 | Не смешаны target/AS-IS, N1/N2, статус покрытия/решение о релизе; нет неподтверждённых FULL/ABSENT и ложного подтверждения тестов |
| P0 | Идентифицированы baseline и связь с актуальным ID/ответственностью; сохраняются действующие обязательства и существенные продуктовые границы |
| P1 | Статус обоснован конкретным поведением и ссылками; gap и unknown различимы; критерий FULL не сводится к coverage MVP |
| P1 | Правила L1 непротиворечивы, исключены искусственные агрегаты; результат позволяет выбрать следующий ограниченный target без переписывания Map |
| P2 | Повторно использованы существующие evidence, минимум дублирования, читаемость |
| P3 | Редакционные замечания |

PASS/FAIL/NOT ASSESSED с указанием фактов; review severity не GitHub scheduling priority. P0/P1 должны быть устранены до принятия; P2/P3 — по решению владельца. Contract acceptance и acceptance полного assessment — разные результаты.

## 4. Пилотное применение

Выбраны шесть предложенных L2: C01 — каталог с lifecycle; C15 — authority и изменение действующей семантики; C18 — принятый end-to-end срез и расширенный target; C19 — исторический пользовательский опыт; C24 — спецификация нормализации не равна реализации; C33 — отложенная target capability и граница read-only. Это статическая целевая проверка контракта по доступным материалам, не новый запуск тестов, не полный аудит кода/эксплуатации. Статусы предварительны. Ссылки ниже закреплены на baseline или исходном PR с указанием, что он исторический.

| ID | N1 | N2 |
|---|---|---|
| C01 | PARTIAL (инспекция) | PARTIAL (инспекция + исторический run) |
| C15 | PARTIAL (инспекция, исторический inventory; ограниченная уверенность) | PARTIAL (принятый сценарий, инспекция) |
| C18 | PARTIAL (инспекция materialization и тестов) | PARTIAL (принятый экспорт, инспекция) |
| C19 | UNKNOWN (owner testimony о ценности; неполный охват) | UNKNOWN |
| C24 | UNKNOWN (исторический design) | UNKNOWN |
| C33 | UNKNOWN (исторический design) | UNKNOWN (вне доставленного MVP) |

### C01 — Resource Identity

N1: подтверждена существенная часть каталожного результата статической инспекцией [commands.py](https://github.com/lehater/napms/blob/42481577fab7f795cf3a2118b7b6f1c3c075d066/backend/src/napms/contexts/resource_catalogue/application/commands.py) (register, list/get, add/set/clear endpoint, site/responsibility) и [resource HTTP adapter](https://github.com/lehater/napms/blob/42481577fab7f795cf3a2118b7b6f1c3c075d066/backend/src/napms/platform/http/resource_catalogue.py); прежний inventory классифицирует узкую регистрацию как I. Проверка полного пути сохранения истории identity и retirement на этом SHA не выполнена; absence не заявлена. N2: [PR #67](https://github.com/lehater/napms-2/pull/67) описывает реализованный локальный каталог с атомарным созданием Resource + unresolved Endpoint, проверками grants и 39 focused tests на историческом HEAD 534d46b9d66f1f80a0936f901d0e191da97038f3; [current tests](https://github.com/lehater/napms-2/blob/d17daf4796bf1c5ab1522f7beb68cde82ebb75f9/tests/test_resource_catalog.py) содержат atomic creation и address change/identity assertions; [current HTTP](https://github.com/lehater/napms-2/blob/d17daf4796bf1c5ab1522f7beb68cde82ebb75f9/src/napms/http.py) содержит create/list/get Resource, endpoint update. В просмотренной поддерживаемой HTTP-поверхности нет самостоятельного retirement/update Resource identity, полный lifecycle/history не подтверждён. Это ограничение проверенной поверхности, не доказательство отсутствия всех альтернатив. N1 lesson: identity не равна адресу; проверить историческую модель фактов, не переносить код.

### C15 — Authorized Access Decisions

N1: [HTTP application](https://github.com/lehater/napms/blob/42481577fab7f795cf3a2118b7b6f1c3c075d066/backend/src/napms/platform/http/app.py) содержит decision, justification, operational-state handlers; historical inventory I для terminal decision, accepted requirements REQ-PERM-001..003. Положительный вывод ограничен найденной реализацией обычного решения (историческая инвентаризация + инспекция), полный authority/lifecycle changes/withdrawals и runtime на baseline не проверены. Если review требует подтверждения именно всей цепочки для этого узкого результата, понизить до UNKNOWN до проверки use case. N2: [OpenSpec](https://github.com/lehater/napms-2/blob/d17daf4796bf1c5ab1522f7beb68cde82ebb75f9/openspec/specs/access-decisions/spec.md) требует отдельный effective server grant и terminal PENDING→ALLOWED/DENIED, DENIED не создаёт Rule, identity/provenance; [acceptance tests](https://github.com/lehater/napms-2/blob/d17daf4796bf1c5ab1522f7beb68cde82ebb75f9/tests/test_acceptance.py) AC03/04/05/08; [PR #55](https://github.com/lehater/napms-2/pull/55) owner-accepted локальный сценарий и исторический Verify. Current HTTP имеет terminal decision, нет отдельного withdraw/change decision на просмотренной поверхности; Need всё ещё обязателен по принятой модели. Gap относительно target: техническое обоснование без Need не входит в действующую семантику; это не нарушение OpenSpec. Неизвестны полнота иных authorization lifecycle и пригодность production authority. Историческое различение rejection и operational state — полезный предметный опыт, не готовая модель revocation.

### C18 — Required Policy Generation

N1: [materialization HTTP handler](https://github.com/lehater/napms/blob/42481577fab7f795cf3a2118b7b6f1c3c075d066/backend/src/napms/platform/http/app.py) и [integration tests](https://github.com/lehater/napms/blob/42481577fab7f795cf3a2118b7b6f1c3c075d066/backend/tests/integration/postgres/test_access_request_transaction.py) test_policy_materialization_resolves_addresses_and_emits_provenance / test_policy_materialization_keeps_policy_row_when_address_is_missing. Подтверждён реализованный узкий путь по инспекции и историческому inventory; выполнение тестов на baseline не проверено. Полнота условий target (включая enforcement context, direction, time) и неопределённая applicability не установлены. N2: [accepted PR #55](https://github.com/lehater/napms-2/pull/55), [actual download and test evidence](https://github.com/lehater/napms-2/blob/d17daf4796bf1c5ab1522f7beb68cde82ebb75f9/docs/evidence/semantic-labels-current-policy.md), historical Verify [43426485126](https://github.com/lehater/napms-2/actions/runs/43426485126), HEAD fa5e8c178662a22d632b98bdcb2ac8bd89234dc4; [current export spec](https://github.com/lehater/napms-2/blob/d17daf4796bf1c5ab1522f7beb68cde82ebb75f9/openspec/specs/policy-export/spec.md), [current acceptance tests](https://github.com/lehater/napms-2/blob/d17daf4796bf1c5ab1522f7beb68cde82ebb75f9/tests/test_acceptance.py) AC01/02/06/07/08. Selected Rule/current authorized ACTIVE subset, JSON/CSV provenance, single server time and READY/INCOMPLETE; evidence applies to historical local-demo, current spec/tests inspected, no new run. Gap: selected/current export is not the full target selection (organization/application/site/network/enforcement/direction); current evaluationAt is not client-selected historical evaluation. Unknown: all broader scope combinations and applicability. N1 lesson: preserve identities and incomplete address rows rather than silently dropping policy.

### C19 — Connectivity Investigation

N1: current Map explicitly records owner evidence of demonstrated value; [legacy scoped inventory requirements](https://github.com/lehater/napms/blob/42481577fab7f795cf3a2118b7b6f1c3c075d066/docs-legacy/requirements/scoped-connectivity-inventory.md) and [historical journeys J06](../../docs/research/user-journeys.md) identify intended resource and technical investigation. Historical inventory C19/C20 H/D, not reliable proof of broad current C19. Owner experience is real historical knowledge; scope/version and actual outcomes of investigated communications not sufficiently specified to attribute implemented subset at the pinned SHA. UNKNOWN rather than ABSENT. N2: accepted catalogue/Rule views may support investigation but are not automatically an integrated C19 result across assertion types. No sufficient evidence of such result in inspected corpus. UNKNOWN; next check actual scoped investigation and distinguish authorized/configured/observed data. Clarify historical version/scenario with owner if needed for later planning.

### C24 — Data Normalization

N1: [TAE requirements](https://github.com/lehater/napms/blob/42481577fab7f795cf3a2118b7b6f1c3c075d066/docs-legacy/requirements/technical-access-evidence-core.md) describe normalized source-qualified data, temporal statements, rule action/order and rejection of silent partial normalization. Historical inventory D. These are valuable design knowledge, not runtime evidence. UNKNOWN. N2: [current code surface](https://github.com/lehater/napms-2/blob/d17daf4796bf1c5ab1522f7beb68cde82ebb75f9/src/napms/http.py), current Map and Roadmap provide no sufficient evidence of reusable external source normalization across supported inputs. Address canonicalization in Resource catalog is not C24 normalization. UNKNOWN; seek actual import/normalization code + assertions with provenance, uncertainty and preserved source semantics. Separate C24 from interpretation C29 and acquisition C60. Responsibility for proactively maintaining source freshness remains open; record observed source limitations, do not assume owner decision.

### C33 — Controlled Network Policy Changes

N1: [legacy realization MVP](https://github.com/lehater/napms/blob/42481577fab7f795cf3a2118b7b6f1c3c075d066/docs-legacy/requirements/access-policy-realization-mvp.md) describes comparison and safe change intent; not evidence of execution. UNKNOWN. N2: [Roadmap](https://github.com/lehater/napms-2/blob/d17daf4796bf1c5ab1522f7beb68cde82ebb75f9/docs/product/roadmap.md) explicitly excludes firewall automation from the historical MVP and locates device correction outside then-current plan. [Current HTTP](https://github.com/lehater/napms-2/blob/d17daf4796bf1c5ab1522f7beb68cde82ebb75f9/src/napms/http.py) inspected, no device execution surface identified. These are strong scope clues, not an exhaustive audit proving absence of all direct/delegated execution, hence UNKNOWN. If subsequent bounded audit establishes no executor in baseline, ABSENT is appropriate. No implication that read-only increment is unusable, and no priority assignment. Change preparation/export (C31/C32) and operation success vs independent policy reassessment remain distinct.

### Контрольные случаи и уточнения по пилоту

Ни одна из шести расширенных capabilities не имеет достаточно доказательств FULL на всей ответственности. Не искусственно объявлять полный target ради демонстрации шкалы. Для положительного контроля используем фактически засвидетельствованный узкий результат C18: исторический accepted local-demo selected/current JSON/CSV export с provenance и READY/INCOMPLETE (PR #55, retained downloads). При критерии «только этот проверенный сценарий» результат покрыт; при фактической единице оценки C18 остаётся PARTIAL. Этот контроль не добавляет новый capability ID и не присваивает FULL актуальной карте.

Синтетические контрольные входы для проверки правил, не результаты оценки NAPMS: (a) все существенные критерии capability подтверждены применимыми результатами и нет unknown → FULL; (b) один существенный сценарий подтверждён, другой не исследован → PARTIAL с неизвестным, без вымышленного gap; (c) только целевая спецификация → UNKNOWN; (d) исчерпывающий ограниченный baseline подтверждает отсутствие способности → ABSENT; (e) parent children FULL/FULL + подтверждён интегральный результат → FULL, при неизвестной интеграции и доказанных значимых дочерних результатах → PARTIAL; (f) ABSENT/UNKNOWN без положительного результата → UNKNOWN; (g) FULL/ABSENT → PARTIAL при существенном покрытом результате родителя. Проверка логики по определениям, не автоматический тест.

Изменения контракта после пилота: (1) явно разделены gap и unknown внутри PARTIAL; (2) введена привязка свидетельства и оценки к разным SHA при историческом run; (3) FULL требует целого target, не accepted MVP; (4) уточнено отсутствие реализации vs выход за доставленный scope; (5) owner testimony не превращается в универсальную оценку C19; (6) введено условие интегрального результата L1, а не простая агрегация детей. Отдельная шкала maturity/evidence confidence/operability не понадобилась.

## 5. Открытые вопросы и следующий шаг

1. Owner: согласовать четырёхстатусную модель и смысл PARTIAL при неизвестном остатке (подтверждённый минимум, не оценка доли).
2. Owner: согласовать, что в первом полном assessment достаточно статической инспекции и доступных исторических результатов для ограниченного вывода, с целевыми runtime проверками только там, где это меняет решение; FULL/ABSENT требуют достаточного подтверждения полной ответственности.
3. Owner: согласовать один актуальный Markdown assessment, исторический inventory остаётся отдельным provenance; не модернизировать прежнюю структуру #80 до выбора инкремента.
4. Ограничения: полные закрытые руководства не изучены; baseline N1 не доказывает другие исторические развертывания; N2 runtime на текущем SHA не запущен; нет фактического FULL/ABSENT среди шести pilot cases; нужна независимая проверка обоснованности слабых N1 PARTIAL и, при необходимости, один дополнительный положительный case до принятия. Не выдавать данный пилот за завершённую инвентаризацию. Нет Project API или локального checkout в текущем runtime. Нельзя утверждать literal git diff --check или OpenSpec CLI checks; OpenSpec не изменяется.
5. Сохранить видимость открытого вопроса proactive external data freshness, не менять обязательность Need без отдельного OpenSpec решения, C33 не блокирует read-only продукт.

После owner discussion и независимого review P0–P3 подготовить отдельным согласованным изменением минимальный канонический контракт engineering/contracts/capability-assessment.md и, если нужно для навигации, обновить ссылку в Engineering Profile. Не менять утверждённые Vision/Map, Roadmap, OpenSpec и код в этом PR. К полной оценке 50 capabilities переходить только после принятия контракта владельцем. Предлагаемая глубина: сначала shallow coverage всего продукта, затем углубление только для выбранного полезного инкремента.

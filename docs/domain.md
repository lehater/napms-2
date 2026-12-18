# NAPMS-2 — Domain Model

The existing first-slice baseline below retains its original status, semantics and obligations. The Communication Set Workbench section adds an accepted bounded conceptual target model; the source-preserving comparison and domain-data matching refinement (UC-07/16) is accepted in [PR #221](https://github.com/lehater/napms-2/pull/221) (see [owner acceptance and review exception](https://github.com/lehater/napms-2/pull/221#issuecomment-7796780784)). Existing normative OpenSpec obligations remain unchanged.

## Existing first-slice domain baseline

**Статус:** REVIEW READY; **Confirmed** ниже означает подтверждение источниками NAPMS 1.0. Правило подачи заявки source-only и границы первого среза явно приняты для NAPMS 2.0 (2026-11-06).
**Зафиксированный источник:** `lehater/napms@42481577fab7f795cf3a2118b7b6f1c3c075d066`.

## Сущности и ответственность — Confirmed (исходный NAPMS)

| Понятие | Ответственность и идентичность | Основные отношения |
|---|---|---|
| **Resource** | Стабильная логическая единица управления доступом; identity независима от IP; имеет immutable AuthorityScopeRef | Содержит логические Endpoint |
| **ResourceEndpoint** | Логическое сетевое присутствие со стабильной identity, даже если адрес отсутствует | Принадлежит Resource; текущий HOST либо PREFIX |
| **Application** | Многократно используемый **профиль сетевой коммуникации**, не конкретный программный продукт | Содержит роли Component |
| **Component** | Роль участника коммуникации в пределах одного Application | Участвует в направленных Interaction |
| **Interaction / InteractionRevision** | Устойчивая причина направленной связи; revision фиксирует неизменяемую traffic semantics | Source/destination Components одного Application; TrafficClause |
| **ComponentDeployment** | Конкретный экземпляр размещённого Component на одном Resource | Ссылается на Component и Resource, независимо от IP |
| **BusinessProcess** | Описывает бизнес-процесс и ответственность | Имеет ConnectivityNeed |
| **ConnectivityNeed** | Обоснование потребности в коммуникации; не разрешение | Связывает Process, Interaction и participant Component, независимо от IP/deployment |
| **AccessRequest / AccessSubject** | Конкретный запрос и неизменяемый предмет решения | Subject = source Deployment + destination Deployment + exact InteractionRevision |
| **PolicyRule** | Единственная авторитетная текущая сущность доступа на один exact AccessSubject | Возникает только из ALLOWED; имеет состояние, окно эффективности, evidence и justification |
| **AuthorityGrant / Effective Authority** | Право actor выполнить action в scope в конкретный момент | Проверяется отдельно от BusinessNeed, Resource responsibility и ALLOWED |
| **Policy Export** | Производная, read-only материализация желаемой политики | Выбирает effective PolicyRule; соединяет идентичности, traffic, текущие адреса и provenance |

Источник: [docs/model/strategic/bounded-contexts.yaml](https://github.com/lehater/napms/blob/42481577fab7f795cf3a2118b7b6f1c3c075d066/docs/model/strategic/bounded-contexts.yaml) и соответствующие доменные файлы:
[docs/model/contexts/resource-catalogue/domain-model.yaml](https://github.com/lehater/napms/blob/42481577fab7f795cf3a2118b7b6f1c3c075d066/docs/model/contexts/resource-catalogue/domain-model.yaml),
[docs/model/contexts/application-communication-catalogue/domain-model.yaml](https://github.com/lehater/napms/blob/42481577fab7f795cf3a2118b7b6f1c3c075d066/docs/model/contexts/application-communication-catalogue/domain-model.yaml),
[docs/model/contexts/application-deployment/domain-model.yaml](https://github.com/lehater/napms/blob/42481577fab7f795cf3a2118b7b6f1c3c075d066/docs/model/contexts/application-deployment/domain-model.yaml),
[docs/model/contexts/business-connectivity/domain-model.yaml](https://github.com/lehater/napms/blob/42481577fab7f795cf3a2118b7b6f1c3c075d066/docs/model/contexts/business-connectivity/domain-model.yaml),
[docs/model/contexts/access-policy/domain-model.yaml](https://github.com/lehater/napms/blob/42481577fab7f795cf3a2118b7b6f1c3c075d066/docs/model/contexts/access-policy/domain-model.yaml),
[docs/model/contexts/authority-management/language.yaml](https://github.com/lehater/napms/blob/42481577fab7f795cf3a2118b7b6f1c3c075d066/docs/model/contexts/authority-management/language.yaml).

Список отражает **предметные понятия**. Он не предписывает отдельный агрегат, модуль, сервис, таблицу или Bounded Context на каждую строку.

**Уточнение N2 к D-04:** исходная ACC-модель NAPMS 1.0 допускала несколько Interaction для одной пары с разными причинами. Для NAPMS 2.0 владелец явно изменил правило: уникальность по направленной паре, вся совокупность условий трафика принадлежит Revision. Миграция v7→v8 сохраняет старые Revision и Need как историю и консолидирует дубликаты, не переписывая прежние PolicyRule.

## Минимальная цепочка смысла

`Application → Component → Interaction@Revision` описывает **что и почему передаётся**.

`ComponentDeployment → Resource → Endpoint → текущий AddressRealization` описывает **где это размещено сейчас**.

`BusinessProcess → ConnectivityNeed` объясняет **зачем** нужна коммуникация.

`AccessRequest → ALLOWED/DENIED → PolicyRule` фиксирует **кто запросил, что разрешено и какое желаемое состояние сохраняется**.

`PolicyRule + current realization + traffic + authority + provenance → Export` отвечает **какая политика эффективна сейчас и насколько она технически материализована**.

Это семантический путь; порядок и границы программных модулей отдельно не утверждены.

## Бизнес-инварианты — Confirmed (источник)

| ID | Правило, контрпример | Источник |
|---|---|---|
| D-01 | Resource/Endpoint identity переживают смену или отсутствие IP; нельзя пересоздавать Resource при смене адреса | REQ-RES-001..003 |
| D-02 | Endpoint имеет не более одной текущей реализации HOST **или** PREFIX; ресурс может иметь несколько Endpoint только как одну логическую единицу | REQ-RES-003..004 |
| D-03 | Application — профиль, Component — его роль, а Interaction соединяет только Components *одного* Application; межпрофильная связь недопустима | REQ-APP-001..002, REQ-INT-001 |
| D-04 | **Решение N2 (14.11.2026):** в пределах Application направленная пара source→destination Components определяет ровно один Interaction. Протоколы, порты и различающиеся бизнес-причины описываются внутри объекта и его неизменяемых Revision; B→A — другая пара. | Решение владельца по Issue #75, переопределяет N1 REQ-INT-002..003 |
| D-05 | Deployment identity = конкретные Component и Resource; смена адреса не меняет placement identity | REQ-DEP-001 |
| D-06 | ConnectivityNeed опирается на Process и Interaction, но не создаёт permission; уход Need не переписывает решения и автоматически не отбирает Rule | REQ-BUS-001..007 |
| D-07 | Для NAPMS 2.0 **подача запроса** требует `access.request` на source Resource; право на destination для подачи не требуется. Проверка admission отдельно от ALLOWED/DENIED; отказ на admission не является DENIED | REQ-AUTH-001, REQ-PERM-001; решение 2.0 от 2026-11-06 |
| D-08 | DENIED не создаёт Rule; ALLOWED для точного AccessSubject создаёт/разрешает **один** Rule; повторение не дублирует | REQ-PERM-003, REQ-RULE-001 |
| D-09 | Изменение семантики AccessSubject требует нового решения; изменение адреса, Additional Need или operational state не меняет identity/историю Rule | REQ-PERM-002, REQ-RULE-003..005 |
| D-10 | Effective export: только ALLOWED + Active + satisfied effective conditions на одном evaluation time; неэффективные Rule не дают строк | REQ-EXP-002..003, REQ-EXP-006 |
| D-11 | Экспорт требует полномочий для выбранного scope; один согласованный снимок; результат сохраняет traffic, identities, provenance | REQ-AUTH-002, REQ-EXP-003..004, REQ-PROV-001 |
| D-12 | Отсутствие текущего адреса у effective Rule даёт строку **INCOMPLETE** с идентичностью Resource и null адресом; нельзя молча убрать Rule или выдавать permit READY | REQ-EXP-005, REQ-EXP-007 |
| D-13 | Ответственность OWNER/ADMINISTRATOR, Site или business criticality сами по себе **не** дают security authority | REQ-RES-005; RC domain; AM language |

Ссылки на идентификаторы REQ: [docs/requirements/first-mvp-product-requirements.yaml](https://github.com/lehater/napms/blob/42481577fab7f795cf3a2118b7b6f1c3c075d066/docs/requirements/first-mvp-product-requirements.yaml). Дополнительная трактовка: [docs/model/use-cases/first-mvp-policy-export.yaml](https://github.com/lehater/napms/blob/42481577fab7f795cf3a2118b7b6f1c3c075d066/docs/model/use-cases/first-mvp-policy-export.yaml); [docs/model/strategic/context-relationships.yaml](https://github.com/lehater/napms/blob/42481577fab7f795cf3a2118b7b6f1c3c075d066/docs/model/strategic/context-relationships.yaml).

## Принятые уточнения для NAPMS 2.0

**Request authority — РЕШЕНО (P0, 2026-11-06).** Для создания AccessRequest сервер проверяет effective `access.request` на **исходный Resource** на момент приёма запроса. Полномочия `access.request` на destination Resource для подачи заявки не требуются. В `RequestAuthorityEvidence` фиксируются реально проверенные source-scope, actor и время. Это не разрешает сам сетевой доступ: отдельное решение ALLOWED/DENIED обязательно.

Исходное `REQ-AUTH-001` и сквозной use case поддерживают source-only. В старой [Access Policy domain-model](https://github.com/lehater/napms/blob/42481577fab7f795cf3a2118b7b6f1c3c075d066/docs/model/contexts/access-policy/domain-model.yaml) по-прежнему есть противоречащее требование evidence для каждого участвующего Resource. Факт противоречия сохраняется как provenance; NAPMS 1.0 не изменяется.

**Доверенные роли первого среза — принято на уровне границы.** Actor и grants устанавливаются сервером в изолированном локальном dev/test-профиле. Право создать заявку, право отдельно принять решение и право экспортировать выбранную политику проверяются независимо. Ни переданный клиентом идентификатор, ни `ALLOWED` без полномочий решающего субъекта не дают доступа.

**Export authority:** `policy.export` должен охватывать требуемые scope выбранных Resources; решение source-only относится только к подаче заявки, не к экспорту.

## Вопросы, оставшиеся для OpenSpec и реализации

- **P1 — механизм доверенной идентификации в локальном профиле:** специфицировать конкретный серверный способ сопоставления удостоверения с субъектом и полномочиями; не расширять dev-профиль на сетевую или продуктивную эксплуатацию.
- **P1 — snapshot:** определить реализацию одного согласованного состояния данных на `evaluationAt` без автоматического принятия прежних `PostgreSQL REPEATABLE READ` и `transaction_timestamp()`.
- **P2 — объём adoption:** исторические требования, не включённые в [first-slice.md](first-slice.md), остаются источниками, а не обязательствами нового первого среза.

## Исключено из переноса

Старые Bounded Context boundaries, aggregate decomposition как обязательная структура приложения, persistence schema, API, OIDC integration, Harness Authority/Capability graph, workflow tooling и тестовые/миграционные механизмы. **Исключается привязка к реализации, а не необходимость соблюдения признанных доменных смыслов.**

---

## Communication Set Workbench — conceptual domain model

**Status:** ACCEPTED — owner acceptance on 2026-12-15 following [independent follow-up review](https://github.com/lehater/napms-2/pull/208#issuecomment-7727822696) and [cross-capability assessment](https://github.com/lehater/napms-2/pull/208#issuecomment-7728054981) (ACCEPT; DM-208-01–04 resolved; no new findings). Accepted conceptual basis for Use Case Modeling. The owner-confirmed refinements from the [Use Case Model](system/use-cases.md) below (Collection, descriptive metadata, admission and availability) are integrated through [PR #210](https://github.com/lehater/napms-2/pull/210) after independent ACCEPT and coordinator verification of UC210-01/02. Not a delivery scope, architecture, physical data model or amendment of accepted requirements.

**Basis:** [Product Vision](product/vision.md), [Capability Map](product/capability-map.md), [Product Roadmap](product/roadmap.md), [Operational Scenarios](product/operational-scenarios.md) (particularly OS-05), [Functional Model](system/functional-model.md) (F-04/F-05, F-27–33, F-51; shared F-52–54), integrated baseline [724ed3a7](https://github.com/lehater/napms-2/commit/724ed3a7861f121b78794d07ba18370b68e90314). [Engineering Profile](engineering/README.md) defines the artifact's purpose; the separate [Domain Model contract](engineering/contracts/domain-model.md) was subsequently accepted in PR #196; the original modeling baseline predates that contract. [Communication Set Algebra research](system/research/communication-set-algebra.md) (PR #205) informs the mathematical semantics but does not select a library or architecture. Follow-up evidence: [sections 9–10 at bca80a58](https://github.com/lehater/napms-2/blob/bca80a589712498869b12af439964e818ed8ef83/docs/system/research/communication-set-algebra.md); the research is non-normative. Section 10.6 records the owner's greenfield scope clarification: prototype representation and test data impose no backward-compatibility or migration requirement on the target. Clarifications address [DM-208-01–03](https://github.com/lehater/napms-2/pull/208#issuecomment-7725023060) and [DM-208-04](https://github.com/lehater/napms-2/pull/208#issuecomment-7726702760).

### Scope and relationship to the existing domain

This section elaborates CAP-06.07–.10 and CAP-12.01–.02. CAP-09.01 owns enforcement-device identity and applicability knowledge; sources and snapshots may reference those subjects when known, without duplicating their catalogue. Recognition, access governance, required-policy generation, applicability assessment and actual enforcement are adjacent responsibilities, not prerequisites for working with a valid communication set.

The preceding first-slice model, D-01–D-13 and accepted [OpenSpec obligations](../openspec/specs/) remain in effect. In particular:

- Network Communication below is not the existing Interaction / InteractionRevision, which identifies a directed application-profile relationship and its traffic semantics independently of address realization.
- Configured or observed coverage and working sets are not PolicyRules or access decisions. Only the applicable authorized decision process establishes access authorization; existing Need, exact-subject, authority and decision-provenance obligations are preserved.
- External Representation below is general normalized-data conversion, not a replacement for the accepted [policy-export](../openspec/specs/policy-export/spec.md) contract. That contract preserves identities, provenance, both-resource scope authorization, coherent evaluation and INCOMPLETE rows for missing addresses. Such rows are not executable permits or complete concrete communication values. No implicit omission or reinterpretation of those obligations is introduced.
- The System Context and unrelated legacy Functional Model entries predate parts of the revised Vision. In particular, device configuration change execution and a separately governed transitional-exception lifecycle are not current target responsibilities. Existing accepted obligations are not superseded by target modeling; reconciliation outside this slice is deferred.

### Sources and snapshots (CAP-06)

| Entity | Meaning and identity | Essential information |
|---|---|---|
| Connectivity Data Source | Registered reusable source, with stable identity independent of its mutable description and the infrastructure described. | Identity, name, acquisition description, known described scope. |
| Raw Data Snapshot | Identifiable immutable logical unit of independently acquired source data, possibly comprising multiple jointly meaningful artifacts. | Identity, original content, acquisition time, acquisition-time format information when known, Source Context. |
| Normalized Data Snapshot | Identifiable immutable result of a successful normalization of one raw snapshot for one semantic data type, including a known empty result. Each successful execution creates a new logical snapshot. | Identity, historical raw snapshot identity, normalized data type, normalized content, normalization time, material resolved interpretation basis, source context and limitations. |

Source Context is a value object capturing acquisition-time provenance: registered source reference when applicable, known original source(s), immediate provider, submitting actor, source time or observation period, scope, coverage, quality and uncertainty where known. Distinguish facts about acquisition from claims made by a source. The acquisition time is not necessarily the time of the represented state. Unknown information stays unknown. Retain the material context independently of subsequent modification or disappearance of a source.

Source format describes native representation (including unknown format); Normalized Data Type describes semantic subject matter, e.g. ACL, observed traffic, routing or interfaces. Acquisition-time format claims or evidence remain unchanged. A subsequent normalization may recognize or receive an explicit format indication without modifying or reacquiring the raw snapshot; resolve the format and any interpretation choices needed for faithful normalization before publishing a successful result. Preserve the material resolved interpretation basis with the result, and relevant evidence in failure diagnostics. An unresolved format is not a successful interpretation. They are independent classifications, not separately managed entities. One format may provide several types. A normalized snapshot contains the objects of the selected type, each with its relevant context. ACL objects have local identity within the snapshot, can be independently selected and each expresses its own effective permitted Communication Set. Their identity is qualified by the containing snapshot; no global ACL identity across snapshots or independent ACL retention lifecycle is required. Other types have their own semantics and object granularity; not all normalized content consists of communication sets.

| Relationship | Cardinality and meaning |
|---|---|
| Registered source — raw snapshot | One source has zero or more acquired snapshots; a snapshot originates from zero or one registered source. One-off submission needs no registration. A source may describe many infrastructure objects and vice versa. |
| Raw snapshot — normalized snapshot | A raw snapshot may yield zero or more normalized snapshots across types and executions; each normalized snapshot has exactly one historical raw snapshot origin. This is provenance, not a lifetime dependency. |
| Normalized snapshot — ACL objects (ACL type) | Zero or more locally identified objects as appropriate to the valid type-specific result; each belongs to one containing snapshot. An existing ACL with no permitted coverage is not the same as absence of ACL data. |
| Snapshot — context | Each snapshot carries its material provenance and semantic context, which may contain explicit unknowns. A live source or original payload is not required for the retained context to remain meaningful. |

Multiple independently registered sources do not jointly constitute one raw snapshot. Their data remain separate acquisitions; later combination is a distinct operation where semantically applicable. A single provider can deliver jointly meaningful artifacts and evidence about multiple original subjects or sources. An acquisition can yield multiple independent snapshots, and failure of one need not invalidate others.

#### Snapshot invariants and normalization outcomes

- Registration, modification and removal of a reusable source are independent of snapshot retention. Previous provenance is unchanged by later source edits. Source removal does not cascade-delete snapshots.
- Preserve original raw content unchanged even when format is unknown or normalization is unsupported, subject to security and retention conditions. Distinct acquisitions may have identical content but distinct identities.
- Normalization does not modify raw content. Interpret all relevant data of the selected type within the raw snapshot, resolving necessary referenced definitions and preserving separate object identities and context; do not implicitly union ACLs.
- Semantic atomicity is per raw snapshot and selected normalization type for each execution. Unsupported syntax or conditions affecting meaning, unresolved necessary references or other interpretation failures preclude publishing a partial usable normalized snapshot for that execution/type. Different types and previously successful executions are independent.
- For ACLs, interpret ordered permit/deny rules, default action and applicable supported conditions into effective positive-only permitted coverage. Native syntax and deny rules remain in raw evidence. Never silently broaden or narrow coverage to fit the supported model.
- Distinguish complete nonempty result (new snapshot), complete empty result (new snapshot), established absence of relevant data (no snapshot), and interpretation failure (no snapshot, attributable diagnostics). Completeness of interpretation is distinct from source coverage, freshness and quality. Empty data is not a substitute for missing or failed input.
- Automatically retain successful normalization results under CAP-06.08, independently of explicit CAP-12 saving. Repeated successful normalization creates a new logical snapshot without replacing prior results, even if content is equal. No managed version chain or physical duplication is implied.
- Raw and normalized snapshots have independent retention policies. Expiry or deletion of an original does not delete retained normalized results. Preserve historical identity, material provenance and an indication of original-evidence unavailability; do not imply an available live reference. A retained normalized value remains usable within its stated limitations.

Normalization Outcome is a value-level result distinguishing the four semantic interpretation outcomes above, with affected raw snapshot/type and diagnostics where relevant. Successful interpretation and established automatic retention are distinct facts; retention failure does not establish a successful retained snapshot or fictitious identity. It does not erase prior evidence or independent successes. It is not a separate managed execution entity or a mandatory execution-history catalogue. The retention of operational diagnostics and physical deletion/archiving mechanisms are not decided here.

### Network communication and mathematical coverage (shared semantics)

| Value concept | Meaning |
|---|---|
| IP Address / IP Address Range | A typed address or inclusive contiguous interval within one address family. A single address, CIDR or interval may express equivalent coverage. |
| Address Pair | One directed pair of source and destination IP addresses; ordinary IP communication uses the same family. |
| Address Pair Set | Mathematical set of directed address pairs, preserving their source/destination correlation. |
| IP Protocol | Numeric IP protocol identifier (8-bit namespace); its selector and applicable parameter semantics must be defined in the relevant interpretation. |
| Protocol Parameter / Constraint | A semantically defined parameter with its own value domain and applicability, or a restriction on admissible values/combinations. Not an arbitrary descriptive annotation. |
| Port / Port Range | Integer in 0–65535 or inclusive contiguous interval for protocols with applicable port fields. |
| Traffic | One elementary protocol-tagged value in an applicable parameter domain, independent of concrete source/destination addresses. |
| Traffic Region | Description of a subset of traffic coverage (e.g. TCP with two port ranges, ICMP with correlated type/code, or a protocol-only selector). |
| Traffic Set | Mathematical set of Traffic values independent of description or decomposition. |
| Network Communication | One admissible combination of a directed Address Pair and Traffic value; not an observed packet, connection, Interaction identity or authorization. |
| Communication Region | Description of a subset of communication coverage; may express a product of address and traffic subsets subject to admissibility. |
| Communication Set | Mathematical set of Network Communications, preserving joint address/traffic correlations independently of representation. |

#### Typed protocol domains and semantic universe

Let A be the typed domain of directed address pairs, T the disjoint union of protocol-tagged parameter domains D_p, and U the admissible subset of A × T. A Communication Set S is a subset of U. Traffic Set and Address Pair Set have the corresponding extensional subset semantics. The admissibility conditions include address-family, protocol and relevant header/parameter applicability. Protocol identification must distinguish, where material, an immediate IPv6 Next Header selector from a resolved transport-protocol selector; a numeric identifier alone does not determine the interpretation.

Each value's semantic universe and material interpretation must be unambiguously determinable and retained through saving, reuse, transformation and conversion, including empty sets and unconstrained selectors. This does not mandate a separate entity or version field. Operations require a justified common interpretation; changes in supported protocols, parameters or granularity do not silently change a retained value. An exact meaning-preserving mapping is required when comparing or converting across different universes. A source wildcard must not be restricted to the currently implemented subset while claiming full equivalence.

Protocol domains are typed and can have dependent parameters. Illustrative examples: TCP/UDP source and destination ports; TCP flags; ICMP/ICMPv6 type and code (code interpretation depends on type); SCTP/DCCP ports; optional GRE key or ESP/AH SPI. These examples do not commit to support. Header presence and field applicability matter, including fragmentation and encapsulation where relevant. Protocol-only coverage selects the entire applicable protocol domain; it does not fabricate zero ports. It can be represented without detailed parameter support only if truly unconstrained over those parameters or an exact abstraction is justified. Unknown conditions cannot become wildcards. Unsupported conditions affecting coverage require explicit failure under the normalization/conversion invariants. Nonlocal or dynamic conditions (e.g. connection state, interface applicability, routing, L7 identification) are not automatically protocol parameters; separate semantics are needed where they affect coverage.

For applicable numeric port fields the target range invariant is 0 ≤ start ≤ end ≤ 65535. Port zero is representable; this does not assert that every value is a valid ordinary application service. Unconstrained port coverage over the full target numeric domain is expressed by the interval 0–65535. Source-native named services, object groups, wildcard tokens and other format-specific syntax are resolved by the corresponding normalization adapter into equivalent normalized values. Presentation shortcuts are not domain values. Unknown, inapplicable and known unconstrained values remain distinct. A protocol without applicable port fields has no fabricated port coordinates.

The conceptual model admits IPv6, but delivery priority and the supported protocol/condition matrix remain for requirements. TCP/UDP and protocol-only selectors are initial analysis candidates, with ICMP type/code a priority extension candidate; no release scope is committed. Protocol-specific domains may be refined without redefining classical set algebra; compatibility and exactness still require justification. No universal arbitrary-attribute model, physical decomposition or engine choice follows.

#### Extensional coverage and correlation

A region represents coverage without enumerating elementary points. The set is the union of its described regions. Equal coverage does not depend on order, duplicates, overlaps, number of rows or syntax. Empty sets are valid mathematical values. Duplicates and overlaps are representational redundancy, not intrinsic mathematical errors. No globally minimal region count, mandatory canonical form, disjoint partition or fixed region-count limit is a mathematical invariant.

In general a Communication Set cannot be reconstructed by multiplying its independent address and traffic projections. For example, {(a1,t1),(a2,t2)} and {(a1,t2),(a2,t1)} have the same projections but different coverage. Preserve address-pair and traffic correlations; an existential projection does not establish uniformity over every address pair. A product block can be used only where its joint coverage is warranted and admissible.

Classical set operations and relations (F-32) operate on compatible coverage: union, intersection, directed and symmetric difference, subset selection, equality, inclusion, overlap and disjointness. Coverage-preserving restructuring (deduplication, consolidation, decomposition) preserves membership. Deliberate coverage changes are distinct. Operands are not modified; results are normalized values. Scope/time and assertion compatibility govern real-world interpretation separately from mathematical compatibility. Incompatible or indeterminate requested semantics must be exposed, not silently coerced.

#### Shared traffic semantics and existing InteractionRevision

The target InteractionRevision (CAP-02) owns an immutable, nonempty Traffic Set value describing the traffic of its directed logical Component relationship independently of address realization. TrafficClause is a description of a Traffic Region, not a second mathematical model. Revision identity, history, publication and exact AccessSubject references are not determined by mathematical equality. A valid empty Traffic Set does not imply a valid published revision, revocation of access or absence of a need.

Target publication may accept overlapping or duplicate descriptions of the same coverage; simplification must preserve semantics and any material provenance. No fixed region-count ceiling is a domain invariant; resource limits may be requirements. The target is greenfield; the experimental implementation does not constrain its mathematical semantics. Align implementation and affected specifications in subsequent approved work. This model does not itself amend accepted OpenSpec or change implementation.

For later required-policy derivation (CAP-05), an eligible exact authorized AccessSubject contributes coverage by combining its associated directed realized address pairs and exact revision traffic value, subject to U and applicable scope/time and authority. Aggregate eligible contributions by exact union without cross-multiplying unrelated participants. Missing addresses remain incomplete under existing policy-export obligations. Recognition (CAP-07) may use restricted address/traffic relations and catalogue knowledge; equal traffic does not establish a logical identity, need, approval or reachability. CAP-06/12 operations do not require catalogue recognition or authorization of the traffic itself. These are shared semantic relationships, not a new integration requirement or a redesign of adjacent capabilities.

**Source-preserving sectorization (UC-07/16; accepted target refinement).** A sector is a region in a determinate typed coordinate space with constant membership in each participating input area. For comparison of two compatible complete Communication Sets A and B in U, partition A union B into pairwise-disjoint regions; for every resulting region R and input region X, either R is contained in X or their intersection is empty. Retain the source-qualified reference of every containing input region, including multiple overlapping input regions and one-side-only sectors. The union of sectors bearing an operand's membership equals that operand's original coverage. Operand reversal preserves the coverage associated with each source and each source-membership class (up to source labels and extensional equality); it does not prescribe one globally canonical geometric decomposition or minimum region count. This is a reusable contract for comparison, not mandatory per-region lineage for every set operation.

**Partial facts and typed comparison scopes.** A domain input can be an independently supplied complete directed communication description only when the actual catalogue data establishes the concrete source/destination pairing and traffic semantics. A profile-level InteractionRevision and independent deployments of the participating Components do not alone establish which deployment pairs communicate. A candidate for an existing artifact sector can follow such a directed profile relationship when the sector supplies the matching concrete address pair; do not turn all possible combinations of deployments into independent catalogue coverage or imply an AccessSubject, permission or actual reachability. This distinction does not introduce a requirement to use access-policy records. A resource with a known address alone, a deployment with a known side, or a revision reached through that side may instead supply facts over only some coordinates (e.g. source address or destination address with traffic), with explicit role where warranted, source references and retained correlations. An unqualified resource address fact is role-neutral in the catalogue; use it in source or destination coordinate comparisons independently without asserting either role as a stored catalogue fact. Missing coordinates are absent facts, not unrestricted selectors. F-06 supplies such inputs without manufacturing cross-products of unrelated endpoints, applications or revisions. The same partition contract applies to comparable areas in their determinate coordinate scope. For every applicable partial input area P over coordinates J and every resulting full communication sector R, the projection of R onto J must be wholly contained in P or disjoint from P, using the warranted endpoint role and joint correlations. Retain the corresponding scoped source membership. Apply these boundaries within existing complete communication coverage only; this does not add membership to U. For example, with a fixed destination and other dimensions, a complete artifact covering source addresses a and b with ports 80 and 81, and a source/traffic fact covering only (a,80) and (b,81), requires sectors distinguishing the two matching combinations from the other two, even though their marginal projections coincide. Partition the partial area's own explicit scope, including the residual not intersecting comparable projections, with original source membership. For example, an address-only catalogue /24 and an artifact source /25 within it yield an overlapping address fragment and a domain-only /25 fragment, both linked to the original /24; the latter does not assert any communication pair. A comparison artifact can retain dimension-scoped fragments and references as comparison context; only complete joint regions are Communication Set members. Domain-only complete descriptions remain distinguishable from artifact membership and carry only their warranted assertion context. No domain-only partial fragment may be treated as a full communication or exported as such. Do not equate independent projections with exact joint coverage. The choice of representation and algorithm for typed partial inputs remains implementation/design work; these are semantic constraints.

**Current candidate derivation on a finished communication sector (UC-16).** Source and destination address ranges are evaluated independently against current accessible ResourceEndpoint realizations; a candidate's coverage must contain the entire applicable sector range. A resource without an address realization cannot ground a candidate; a known address without a deployment can still match by address. Keep all covering HOST/PREFIX candidates; no specificity ranking. Only for address-matched resources, follow actual ComponentDeployment, Component and directed Interaction/InteractionRevision relationships, respecting the source/destination role. A traffic candidate must cover the sector's complete applicable traffic values within the compatible typed semantic universe. With neither address side matched there is no traffic search. If both sides and one directed revision join the corresponding deployed Components with matching traffic within one Application, expose that complete match. One-sided or separate unrelated matches remain explicitly partial and cannot establish a full directed relationship. Catalogue records with a partial overlap on a fixed sector may be inspected as such but are not eligible whole-sector links. Candidate searches apply to existing sectors and do not cut them. Facts are not interpretations; no priority rule, default recommendation, automatic link, confidence score or real-world identity assertion follows. Each preparation of domain comparison inputs and each current candidate evaluation uses an internally consistent, determinate basis of accessible supplied catalogue facts; inability to establish that basis is an evaluation limitation, not absence or a complete match. This does not guarantee catalogue accuracy or the latest external state.

### Context and working sets (CAP-12)

**Communication Set Context** is a value object carrying assertion meaning, known provenance, time or period, scope and material evidence limitations. **Contextualized Communication Set** is the combination of one Communication Set value and its context. A context may be sparse, but must not invent missing information or discard material qualifications. It may preserve references or captured facts as appropriate; references alone must not make essential meaning disappear when original evidence expires.

Assertion meaning and derivation are distinct dimensions. Configured coverage expresses what an interpreted ACL permits within its stated context; Observed coverage expresses interactions observed within a stated scope and period; Authorized coverage is supported by effective authorized access decisions; Proposed coverage expresses a proposal or intended communication without implying approval. These are meanings, not lifecycle states or an exhaustive taxonomy. Derived describes origin (a transformation result), not a mutually exclusive assertion kind. Direct input does not establish a configured, observed or authorized fact merely by supplying a claim. A coverage-only result may have no warranted source-specific assertion about all of its elements.

A restructuring of one set that preserves its coverage and material context can preserve its assertion meaning. For mixed or derived coverage, retain material source/assertion distinctions and limitations; assert facts about the whole or a portion only where supported. For example, union of observed ports 83–89 and configured ports 80–85 (all other coordinates equal) covers ports 80–89, but is not wholly observed or wholly configured. Even two configured ACLs from different devices do not establish that the union is configured on either device. Mathematical equality does not imply equality of context, provenance, infrastructure state, applicability or authorization. Lack of observation does not establish lack of permission or reachability.

Minimum context granularity remains the set for ordinary CAP-12 transformations. **Scoped comparison result (UC-07/16, accepted target):** a comparison working value contains the exact disjoint sector geometry of complete comparable inputs, material context and source-qualified membership references for each sector. In a domain comparison it can also retain typed partial fragments and their construction-time source membership in the dimension scope; these are not Communication Set membership. A calculation-time reference indicates contribution to the partition, not a current catalogue match, user attribution, authoritative knowledge or generic history. The comparison value is independently usable and explicitly saveable under the existing named-set lifecycle, including before choices are complete; no new catalogue-draft or managed version entity is required. Source-qualified membership must remain interpretable within the result even for a transient/direct input or later unavailable original; an input need not be independently saved or assigned a permanent catalogue identity. Original content and protected source details remain subject to availability and authority. Saving/copying retains geometry and scoped references, not all source payloads or copies of catalogue attribute values.

A current catalogue candidate is a derived finding for an already formed sector, not persistent source membership. Search on demand using the sector geometry and currently accessible catalogue data, including after reopening the value. Do not store a candidate list as such. Each complete sector can retain zero or one explicitly user-selected stable catalogue reference. A reference identifies a catalogue record, not a selected relationship path, a synthetic merge of attribute bundles or proof that every associated relationship is true. Current search explains the applicable role/path alternatives for the referenced record; selecting that record does not disambiguate distinct paths. Eligibility of the retained record is assessed against the same candidate criteria when requested; no historical role/path snapshot or inferred attribution is implied. Before accepting a new or replacement choice, establish its eligibility on a consistent current evaluation basis; if eligibility has changed or cannot be established, do not install the new link, retain the previous working choice, if any, and expose the limitation or refresh the candidates. Current attributes and related context are resolved from the catalogue. Matching can expose multiple role-consistent references to existing records; one selected reference does not silently select additional records. No global user-association store, automatic ranking or auto-assignment. If the catalogue changes, the existing sector and selected reference do not change; a now nonmatching reference is distinguished from a deleted or inaccessible one within permitted visibility and may be explicitly replaced or removed. Catalogue changes neither trigger re-sectorization nor alter the original comparison evidence. Changing a selected reference after retrieval is a working-value edit; explicitly saving the edited value creates an independent named snapshot under the existing lifecycle.

Explicit re-sectorization rebuilds the result from current inputs and applicable boundaries, creating an independent working value. When repeating an artifact/catalogue comparison, the communication operand is the previously selected artifact coverage, recoverable from the retained source membership under applicable authority, unless the actor explicitly selects a replacement. Use current supplied catalogue facts, excluding old catalogue-only coverage unless it is independently part of a newly selected communication operand. The prior result's union and partition are not implicit input coverage or imposed boundaries. Choosing that union deliberately as a new operand is a separate comparison. If the required original coverage cannot be recovered, expose the limitation or require an explicit replacement rather than silently substitute the previous union. A previously selected link may be preserved only for a communication sector with exactly unchanged joint coverage and compatible interpretation when the reference is still eligible. New, changed, split or merged sectors start without an association; no propagation from overlapping old sectors. The previous value is unchanged, and partial associations are a normal saveable state. This rule does not mandate general per-region lineage or association propagation across ordinary transformations. The Workbench assesses neither the reliability of source artifacts nor catalogue accuracy/completeness/timeliness and does not create or modify catalogue records.

**Named Communication Set** is an independently managed entity holding exactly one immutable Contextualized Communication Set value (which can include the scoped comparison context above), with its own stable identity, human-readable name, optional user-maintained description and creation time. Identical coverage (or identical content and context) may belong to different named entities. Names do not establish equality or identity. The saved value is independent of the lifetime of originating snapshots and subsequent normalization.

| Lifecycle operation | Effect |
|---|---|
| Explicit save | Creates a new named entity for a selected valid contextualized value; no prior source snapshot or transformation is required. |
| Retrieve / reuse | Provides the saved value for transformation, conversion or other applicable consumers, subject to authority. |
| Rename / describe | Changes only user-maintained descriptive metadata, not identity, creation time, coverage or captured context. |
| Delete | Ends independent availability of that saved entity, without mutating other retained source snapshots, named sets or independently available derived values. Collections may reference an unavailable member; no cascading collection or member deletion. |
| Transform | Produces a new value or relation finding; neither the input nor a named entity is modified. Saving the result is optional and creates a new named entity. |

No in-place replacement of saved content, managed version chain, automatic saving of intermediate results or mandatory transformation-history catalogue. Retention of named content does not require physical copying. Availability of referenced evidence can change without altering the captured content or its original claims.

A selected source-normalized ACL or observed communication value, a valid directly supplied normalized value, a retrieved named value and a transient transformation result are all eligible inputs to applicable set operations and conversion. Direct normalized input need not create a raw or normalized source snapshot; source-native submissions follow CAP-06 acquisition/normalization as applicable. Invalid or semantically incomplete input is not a valid Communication Set. Admit only the complete valid directly supplied value, including determinate empty coverage; unknown optional provenance is not unknown membership. Do not silently drop fragments or substitute wildcard or empty coverage. A corrected or explicitly changed value may be submitted independently. Applicable consuming functions establish validity without a separate managed admission entity.

A working-only value has no independent named retention by implication. Multiple independently available valid working values may be reused without saving; transformations and failed saves do not silently consume them. Successful named retention changes availability, not semantics. See UC-05–10/12 for loss and interruption guarantees; no managed session or automatic intermediate saving is required.

### Workbench reference curation and descriptions (shared CAP-06/CAP-12)

**Collection** is an independently managed entity representing a curated selection of references to eligible retained materials. It has stable identity, a human-readable name, optional user-maintained description and zero or more member references. A member reference identifies a raw snapshot, normalized snapshot, eligible snapshot-local object (qualified by its containing snapshot identity) or Named Communication Set. A target may belong to multiple collections. A Collection is neither a Communication Set nor a copied or combined dataset; membership does not establish mathematical compatibility, shared assertion meaning, authority or a retention dependency.

| Lifecycle action | Effect |
|---|---|
| Create / retrieve | Establish or access the named collection and authorized member references, including material availability limitations. An empty collection is valid. |
| Describe / rename | Change only collection descriptive metadata. |
| Add / remove reference | Change membership without changing member contents, provenance or independent availability. |
| Delete collection | End availability of that collection without deleting any member. |
| Member expires, is deleted or becomes inaccessible | Other members and the collection remain independent. Expose material unavailability within permitted visibility; do not substitute another object or imply complete resolution. Exact reference cleanup/retention policy is deferred. |

No nested collections, mandatory sharing model, stored procedures or saved query definitions are introduced. A working-only value requires explicit eligible retention before it can become a reference for later reuse. Access to a collection or saved value does not grant access to restricted referenced content or metadata.

**User-maintained descriptive metadata** (name and optional description as applicable) is distinct from captured immutable Source Context, Communication Set Context and normalized content. Authorized descriptive edits may apply to eligible retained source snapshots/objects, named sets and collections; they do not alter captured provenance, source facts, local object identity, membership semantics or traffic authorization. Reusable source descriptions remain governed by F-51. Exact eligible targets, name constraints and authority are requirements work. No arbitrary annotation engine or separately managed description entity is introduced.

### External representation (CAP-06.10)

Representation Format is the classification of an external representation; it is independent of Normalized Data Type and source format. External Representation is a derived value expressing a selected normalized subject in a supported external format and applicable interpretation context. Conversion Outcome is either a valid representation or explicit failure with diagnostics; it does not introduce an independently managed export entity.

Conversion consumes normalized semantic content and its material context, not the identity or lifecycle of the containing entity. Selection may refer directly to a named entity or normalized snapshot object; no separate externally visible retrieval step is required. Transient or directly supplied valid values may be converted without saving. For sets, the interpreted coverage of the output must equal the selected set in the compatible semantic universe; other data types use their own equivalence semantics. If equivalence cannot be established, fail explicitly and do not provide a usable non-equivalent partial output. Material evidence limitations remain visible with the result, even if not expressible in its native syntax.

Conversion does not authorize access, establish actual reachability, determine enforcement applicability, or execute a device configuration change. No managed export history or artifact-retention lifecycle is introduced. Existing policy-export obligations remain separate.

### Integrated relationships and responsibility

The following is a conceptual view of values, entities and possible operations, not a mandatory pipeline, component diagram or persistence schema.

```mermaid
flowchart TD
    DS["Connectivity Data Source (entity)"] -->|"0..1 source; 0..* snapshots"| RAW["Raw Data Snapshot (entity)"]
    ONE["One-off submission"] --> RAW
    RAW --- SC["Source Context (value)"]
    RAW -->|"1 historical origin; 0..* successful results"| NS["Normalized Data Snapshot (entity)"]
    NS --> OBJ["Type-specific objects / values"]
    OBJ -->|"select communication coverage"| CCS["Contextualized Communication Set (value)"]
    DIRECT["Valid direct normalized input"] --> CCS
    CCS --- SET["Communication Set (value)"]
    SET -. "joint address/traffic semantics" .- AP["Address Pair Set (value)"]
    SET -. "joint address/traffic semantics" .- TS["Traffic Set (value)"]
    IR["InteractionRevision (existing entity)"] -. "owns traffic value" .- TS
    CCS --- CTX["Communication Set Context (value)"]
    CCS -->|"transform"| CCS
    CCS -->|"explicit save"| NAMED["Named Communication Set (entity)"]
    NAMED -->|"retrieve value"| CCS
    COL["Collection (entity)"] -. "references" .-> RAW
    COL -. "references" .-> NS
    COL -. "qualified object reference" .-> OBJ
    COL -. "references" .-> NAMED
    CCS -->|"convert"| REP["External Representation (value)"]
    OBJ -->|"convert other normalized types"| REP
```

| Responsibility | Canonical subject |
|---|---|
| CAP-06.07 / F-51 | Reusable source descriptions and lifecycle. |
| CAP-06.08 / F-27–28 | Acquisition and independent retention of raw and successful normalized source snapshots and their provenance. |
| CAP-06.09 / F-29–30 | Faithful type-specific source interpretation. |
| CAP-06.10 / F-33 | Faithful external representation of selected normalized values. |
| CAP-12.01 / F-31 | Explicitly saved named sets and their lifecycle. |
| CAP-12.02 / F-32 | Semantic set transformations and relations, independent of persistence. |
| Shared / F-52–53 | Discovery and profiling of eligible materials; no new independently managed result entity. |
| Shared / F-54 | Collection lifecycle and member reference semantics, independent of member content. |

There are five independently managed entities in this slice, including Collection. Local object identities inside a normalized snapshot do not imply additional independent lifecycle owners. Shared mathematical and contextual value concepts are not duplicated by capability. Applicable action/read/export authority is required throughout; none of these operations establishes traffic authorization. Preserve applicable cross-cutting accountability obligations (including F-15) for attributable material actions and outcomes. The absence of a managed transformation, execution or export history does not waive required activity recording; neither does it mandate persistence of every intermediate value. The accepted [Workbench requirements](system/workbench-requirements.md) (SR-07) establish minimum material event scope and attributable outcome evidence; exact event retention, operating failure conditions and further shared-capability refinements remain open.

### Scenario-based conceptual validation

| Check | Model path and acceptance of meaning |
|---|---|
| S1 Optimize one ACL and convert | Raw snapshot → successful ACL normalization → select local ACL value → coverage-preserving restructuring → equivalent representation; source and input unchanged. |
| S2 Combine two ACLs and convert | Independently select two valid contextualized ACL values → union in compatible universe → derived contextualized value → equivalent representation. No implied combined configured state or automatic saving. |
| S3 Derive coverage from observed traffic | Raw observation snapshot → successful traffic normalization → observed contextualized set with scope, period and limitations. No inference of authorization or unobserved traffic. |
| S4 Repeat normalization without reacquisition | Retrieve available raw snapshot → new successful normalization result with its own identity; old result unchanged. If original unavailable, disclose inability to repeat from it. |
| S5 Independent routing success and ACL failure | Same raw snapshot, distinct types → retain successful routing result; no usable ACL snapshot for failed execution, diagnostics distinguish failure from absence/empty. |
| S6 Direct valid normalized input | Supply contextualized value → transform → explicitly save new named entity. No required source snapshot; retrieve and convert independently. |

These are conceptual adequacy checks, not accepted Use Cases, verified behavior or final MVP scope. Follow-up counterexamples for the same checks: S1/S2 preserve correlated protocol and address constraints, including zero vs wildcard and unsupported conditions; equal projections are insufficient for equality. S3 retains observation scope and does not infer uniform traffic over address pairs. S4 allows later format resolution without rewriting original claims. S5 preserves independent outcome and applicable activity evidence. S6 retains the semantic universe even for empty saved coverage and does not create authorization. Exact cross-universe conversion requires a justified meaning-preserving mapping.

### Open questions and deferred investigation

- Requirements disposition: the accepted [Use Case Model](system/use-cases.md) and [Workbench requirements](system/workbench-requirements.md) establish direct-input validity/admission, IPv4 mandatory and IPv6 deferred for this target slice, nonunique saved-set and collection names with stable identity, independent snapshot retention and default named-set/collection retention until explicit deletion subject to applicable restrictions, distinctions between absence/empty/unavailability/invalidity, and minimum diagnostic/context/accountability obligations. Remaining decisions include concrete format/type/protocol support and context representation, detailed diagnostics beyond the accepted minimum, exact retention/operating parameters and shared authority/audit details. Routing and interface semantic detail beyond the independent snapshot boundary remains for their consuming scenarios. These questions do not require new independently managed entities for the six checks.
- Subsequent specification and implementation work: align InteractionRevision / TrafficClause publication, validation and representation with the shared target traffic semantics. No backward compatibility or data migration for experimental prototype records is required by the owner; existing accepted OpenSpec is not amended by this domain model. Revision immutability and independent authorization remain target invariants.
- Technical research candidate (not a domain attribute, required operation, architecture or implementation commitment): **lazy semantic fingerprinting** of mathematical coverage. Investigate deterministic representation-independent fingerprints within a defined compatible semantic universe and canonicalization version, computing on demand or during existing processing and reusing a valid cached result for immutable coverage. Compare cost, collision handling and exact equality fallback; do not treat a hash match alone as mathematical proof. A fingerprint is neither a human name nor entity identity, nor proof of context or authorization. Potential applications include detecting equivalent ACL coverage across sources and repeated snapshots and accelerating later policy reconciliation. Aggregate required and configured coverage must be compared within the same applicable context; a device's merged rules cannot in general reconstruct the individual original access needs. Evaluate alongside the mathematical-engine candidates in [PR #205](https://github.com/lehater/napms-2/pull/205), without making it a prerequisite for Workbench or selecting an algorithm now.

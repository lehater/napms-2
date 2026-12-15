# NAPMS-2 — Domain Model

The existing first-slice baseline below retains its original status, semantics and obligations. The Communication Set Workbench section adds a bounded proposed target model; it does not supersede accepted obligations.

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

**Status:** PROPOSED — owner-discussed target semantics, pending independent review, owner acceptance and integration. Not a delivery scope, architecture, physical data model or amendment of accepted requirements.

**Basis:** [Product Vision](product/vision.md), [Capability Map](product/capability-map.md), [Product Roadmap](product/roadmap.md), [Operational Scenarios](product/operational-scenarios.md) (particularly OS-05), [Functional Model](system/functional-model.md) (F-04/F-05, F-27–33, F-51), integrated baseline [724ed3a7](https://github.com/lehater/napms-2/commit/724ed3a7861f121b78794d07ba18370b68e90314). [Engineering Profile](engineering/README.md) defines the artifact's purpose; no separate domain-model contract exists at this baseline. [Research PR #205](https://github.com/lehater/napms-2/pull/205) informs the mathematical semantics but does not select a library or architecture.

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
| Raw Data Snapshot | Identifiable immutable logical unit of independently acquired source data, possibly comprising multiple jointly meaningful artifacts. | Identity, original content, acquisition time, source format when known, Source Context. |
| Normalized Data Snapshot | Identifiable immutable result of a successful normalization of one raw snapshot for one semantic data type, including a known empty result. Each successful execution creates a new logical snapshot. | Identity, historical raw snapshot identity, normalized data type, normalized content, normalization time, source context and limitations. |

Source Context is a value object capturing acquisition-time provenance: registered source reference when applicable, known original source(s), immediate provider, submitting actor, source time or observation period, scope, coverage, quality and uncertainty where known. Distinguish facts about acquisition from claims made by a source. The acquisition time is not necessarily the time of the represented state. Unknown information stays unknown. Retain the material context independently of subsequent modification or disappearance of a source.

Source format describes native representation (including unknown format); Normalized Data Type describes semantic subject matter, e.g. ACL, observed traffic, routing or interfaces. They are independent classifications, not separately managed entities. One format may provide several types. A normalized snapshot contains the objects of the selected type, each with its relevant context. ACL objects have local identity within the snapshot, can be independently selected and each expresses its own effective permitted Communication Set. Their identity is qualified by the containing snapshot; no global ACL identity across snapshots or independent ACL retention lifecycle is required. Other types have their own semantics and object granularity; not all normalized content consists of communication sets.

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

Normalization Outcome is a value-level result distinguishing the four outcomes above, with affected raw snapshot/type and diagnostics where relevant. It is not a separate managed execution entity or a mandatory execution-history catalogue. The retention of operational diagnostics and physical deletion/archiving mechanisms are not decided here.

### Network communication and mathematical coverage (shared CAP-06 / CAP-12)

| Value concept | Meaning |
|---|---|
| Network Communication | One elementary directed network interaction in a defined supported semantic universe; not an observed packet, connection or authorization. Its equality is determined by the applicable semantic coordinates. |
| IP Address / IP Address Range | A typed address or inclusive contiguous interval within one address family. A single address, CIDR or interval may express equivalent coverage. |
| IP Protocol | Protocol identifier with applicable protocol-specific coordinate semantics. |
| Port / Port Range | Integer in 0–65535 or inclusive contiguous interval for port-bearing protocols. Port applicability depends on the protocol. |
| Communication Region | Compact value-level description of a region of coverage, e.g. a product of applicable ranges and protocol parameters; not an entity or a required physical representation. |
| Communication Set | Mathematical set of Network Communications, independent of how it is represented. |

The semantic universe distinguishes address families and protocol-specific domains. For ordinary IP communication both endpoints belong to the same family. For port-bearing protocols the coordinates are source address, destination address, protocol, source port and destination port (with the address family distinguished). For supported protocols without ports, port coordinates are inapplicable, not zero or unrestricted. Inapplicable, unknown and unconstrained parameters have distinct meanings; an unknown membership-affecting condition cannot be silently interpreted as unrestricted. Reverse direction is not implicit. IPv4 and IPv6 values are distinct; address translation and overlapping address spaces are not introduced here.

The target conceptual model admits IPv6, but its first-increment support may be deferred if it materially complicates delivery. IPv4, address ranges, protocol, applicable port ranges and portless protocols are the initial analysis focus, not a finalized release commitment. ICMP type/code, TCP flags, connection state and other protocol-specific conditions beyond the chosen semantic universe are not mandatory at this depth. If a condition is necessary for faithful interpretation and unsupported, normalization must fail rather than erase it. Exact supported families, protocols and conditions remain for requirements and delivery selection.

For a compatible semantic universe U, a Communication Set S is a subset of U. A region can represent many elementary values without enumerating them. A set is the union of its represented regions, not the Cartesian product of their independent projections. Semantic equality means identical membership for every element of U; order, duplicate regions, overlaps, number of rows and syntax do not determine equality. Empty coverage is valid. No mandatory canonical representation, disjoint partition, globally minimal region count or specific storage structure follows from normalization.

Classical set operations and relations (F-32) operate on compatible coverage: union, intersection, directed and symmetric difference, subset selection, equality, inclusion, overlap and disjointness. Coverage-preserving restructuring (deduplication, consolidation, decomposition) preserves membership. Deliberate coverage changes are distinct. Operands are not modified; results are normalized values. Scope/time and assertion compatibility govern real-world interpretation separately from mathematical compatibility. Incompatible or indeterminate requested semantics must be exposed, not silently coerced.

### Context and working sets (CAP-12)

**Communication Set Context** is a value object carrying assertion meaning, known provenance, time or period, scope and material evidence limitations. **Contextualized Communication Set** is the combination of one Communication Set value and its context. A context may be sparse, but must not invent missing information or discard material qualifications. It may preserve references or captured facts as appropriate; references alone must not make essential meaning disappear when original evidence expires.

Assertion meaning and derivation are distinct dimensions. Configured coverage expresses what an interpreted ACL permits within its stated context; Observed coverage expresses interactions observed within a stated scope and period; Authorized coverage is supported by effective authorized access decisions; Proposed coverage expresses a proposal or intended communication without implying approval. These are meanings, not lifecycle states or an exhaustive taxonomy. Derived describes origin (a transformation result), not a mutually exclusive assertion kind. Direct input does not establish a configured, observed or authorized fact merely by supplying a claim. A coverage-only result may have no warranted source-specific assertion about all of its elements.

A restructuring of one set that preserves its coverage and material context can preserve its assertion meaning. For mixed or derived coverage, retain material source/assertion distinctions and limitations; assert facts about the whole or a portion only where supported. For example, union of observed ports 83–89 and configured ports 80–85 (all other coordinates equal) covers ports 80–89, but is not wholly observed or wholly configured. Even two configured ACLs from different devices do not establish that the union is configured on either device. Mathematical equality does not imply equality of context, provenance, infrastructure state, applicability or authorization. Lack of observation does not establish lack of permission or reachability.

Minimum context granularity is the set, not each region or elementary communication. Mandatory per-region lineage, arbitrary annotation processing, precedence and aggregation are not introduced. Where the relation between a resulting region and a source assertion has not been retained or established, expose the limitation rather than infer an attribution. Full transformation history is optional; material source context and limitations are not optional where known and relevant.

**Named Communication Set** is an independently managed entity holding exactly one immutable Contextualized Communication Set value, with its own stable identity, human-readable name and creation time. Identical coverage (or identical content and context) may belong to different named entities. Names do not establish equality or identity. The saved value is independent of the lifetime of originating snapshots and subsequent normalization.

| Lifecycle operation | Effect |
|---|---|
| Explicit save | Creates a new named entity for a selected valid contextualized value; no prior source snapshot or transformation is required. |
| Retrieve / reuse | Provides the saved value for transformation, conversion or other applicable consumers, subject to authority. |
| Rename | Changes the name, not identity, coverage or captured context. |
| Delete | Ends independent availability of that saved entity, without mutating other retained source snapshots, named sets or already derived values. |
| Transform | Produces a new value or relation finding; neither the input nor a named entity is modified. Saving the result is optional and creates a new named entity. |

No in-place replacement of saved content, managed version chain, automatic saving of intermediate results or mandatory transformation-history catalogue. Retention of named content does not require physical copying. Availability of referenced evidence can change without altering the captured content or its original claims.

A selected source-normalized ACL or observed communication value, a valid directly supplied normalized value, a retrieved named value and a transient transformation result are all eligible inputs to applicable set operations and conversion. Direct normalized input need not create a raw or normalized source snapshot; source-native submissions follow CAP-06 acquisition/normalization as applicable. Invalid or semantically incomplete input is not a valid Communication Set. Precise validation/admission responsibility belongs to subsequent use-case and requirements analysis.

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
    CCS --- CTX["Communication Set Context (value)"]
    CCS -->|"transform"| CCS
    CCS -->|"explicit save"| NAMED["Named Communication Set (entity)"]
    NAMED -->|"retrieve value"| CCS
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

There are four independently managed entities in this slice. Local object identities inside a normalized snapshot do not imply additional independent lifecycle owners. Shared mathematical and contextual value concepts are not duplicated by capability. Applicable action/read/export authority is required throughout; none of these operations establishes traffic authorization.

### Scenario-based conceptual validation

| Check | Model path and acceptance of meaning |
|---|---|
| S1 Optimize one ACL and convert | Raw snapshot → successful ACL normalization → select local ACL value → coverage-preserving restructuring → equivalent representation; source and input unchanged. |
| S2 Combine two ACLs and convert | Independently select two valid contextualized ACL values → union in compatible universe → derived contextualized value → equivalent representation. No implied combined configured state or automatic saving. |
| S3 Derive coverage from observed traffic | Raw observation snapshot → successful traffic normalization → observed contextualized set with scope, period and limitations. No inference of authorization or unobserved traffic. |
| S4 Repeat normalization without reacquisition | Retrieve available raw snapshot → new successful normalization result with its own identity; old result unchanged. If original unavailable, disclose inability to repeat from it. |
| S5 Independent routing success and ACL failure | Same raw snapshot, distinct types → retain successful routing result; no usable ACL snapshot for failed execution, diagnostics distinguish failure from absence/empty. |
| S6 Direct valid normalized input | Supply contextualized value → transform → explicitly save new named entity. No required source snapshot; retrieve and convert independently. |

These are conceptual adequacy checks, not accepted Use Cases, verified behavior or final MVP scope.

### Open questions and deferred investigation

- Requirements / use cases: supported format/type/protocol combinations; IPv6 delivery priority; exact validation/admission responsibility; name uniqueness rules; retention periods and lifecycle handling; diagnostics; representation of unavailable evidence and material context. Routing and interface semantic detail beyond the independent snapshot boundary remains for their consuming scenarios. These questions do not require new independently managed entities for the six checks.
- Technical research candidate (not a domain attribute, required operation, architecture or implementation commitment): **lazy semantic fingerprinting** of mathematical coverage. Investigate deterministic representation-independent fingerprints within a defined compatible semantic universe and canonicalization version, computing on demand or during existing processing and reusing a valid cached result for immutable coverage. Compare cost, collision handling and exact equality fallback; do not treat a hash match alone as mathematical proof. A fingerprint is neither a human name nor entity identity, nor proof of context or authorization. Potential applications include detecting equivalent ACL coverage across sources and repeated snapshots and accelerating later policy reconciliation. Aggregate required and configured coverage must be compared within the same applicable context; a device's merged rules cannot in general reconstruct the individual original access needs. Evaluate alongside the mathematical-engine candidates in [PR #205](https://github.com/lehater/napms-2/pull/205), without making it a prerequisite for Workbench or selecting an algorithm now.

# NAPMS-2 — Use Case Model: Communication Set Workbench

**Status:** ACCEPTED TARGET — UC-01–15, actor grouping and upstream reconciliation remain owner-confirmed and integrated through [PR #210](https://github.com/lehater/napms-2/pull/210); the bounded model supported System Requirements Modeling integrated through [PR #211](https://github.com/lehater/napms-2/pull/211). UC-16/17 are detailed target use cases proposed in this change from the owner-confirmed Domain-assisted Workbench direction; UC-18 remains a proposed actor goal at actor-goal depth. This model is not a delivery commitment, architecture or amendment of accepted OpenSpec obligations.

**Source baseline:** [c6948e8d](https://github.com/lehater/napms-2/commit/c6948e8d5e31d08cfa341e4647c94457fcf17319), including accepted [PR #207](https://github.com/lehater/napms-2/pull/207) and [PR #208](https://github.com/lehater/napms-2/pull/208).

## Scope and method

System of interest: NAPMS-2, limited here to CAP-06.07–06.10 and CAP-12.01–12.02. Use the current [Vision](../product/vision.md), [Capability Map](../product/capability-map.md), [Operational Scenarios](../product/operational-scenarios.md), [System Context](system-context.md), [Functional Model](functional-model.md), [Domain Model](../domain.md) and [accepted specifications](../../openspec/specs/). The current product scope takes precedence over superseded target proposals in System Context and Functional Model; existing normative obligations remain effective.

Use actor goals and black-box use cases, following Alistair Cockburn, *Writing Effective Use Cases*. Model independent meaningful outcomes, main success scenarios, alternatives and exceptions, preconditions, trigger, success and minimal guarantees, domain constraints and traceability. Avoid UI, API and algorithm design. This is lightweight local tailoring, not a new engineering contract.

## Actors — owner-confirmed

| Role in this model | Existing context | Responsibility in scope |
|---|---|---|
| Workbench User | EA-06, EA-07 and other applicable authorized users | Obtain, interpret, discover, inspect, organize, transform, compare, save, reuse and convert suitable data and sets. |
| Source Administrator | EA-08, source-administration aspect | Manage reusable connectivity data sources. |
| Configuration Evidence Provider | ES-02 | Supply configuration evidence in supported direct exchanges. |
| Traffic Evidence Provider | ES-03 | Supply traffic observations in supported direct exchanges. |
| External Domain Client | ES-06 | Use equivalent authorized domain abilities programmatically. |

A person may play several roles. Existing System Context actors remain unchanged. Roles are not IAM grants. One-off submission does not require source administration. Manual submission is an exchange with the submitting actor; provider roles participate directly only when supported. External clients have no additional authority by virtue of their channel.

## Actor–goal catalog — owner-confirmed

| ID | Goal | Principal role | Functional basis |
|---|---|---|---|
| UC-01 | Manage Data Sources | Source Administrator | F-51 |
| UC-02 | Acquire Source Data | Workbench User | F-27, F-28 |
| UC-03 | Access Source Snapshots | Workbench User | F-28 |
| UC-04 | Normalize Source Data | Workbench User | F-29, F-30, F-28 |
| UC-05 | Restructure Communication Set | Workbench User | F-32 |
| UC-06 | Derive Communication Set | Workbench User | F-32 |
| UC-07 | Compare Communication Sets | Workbench User | F-32 |
| UC-08 | Save Communication Set | Workbench User | F-31 |
| UC-09 | Access Saved Communication Sets | Workbench User | F-31 |
| UC-10 | Manage Saved Communication Sets | Workbench User | F-31 |
| UC-11 | Export Normalized Data | Workbench User | F-33 |
| UC-12 | Create Communication Set | Workbench User | F-32; shared direct-input admission contract with F-31/F-33 |
| UC-13 | Discover Data by Content | Workbench User | F-52; uses F-28/F-31/F-32 |
| UC-14 | Explore and Profile Data | Workbench User | F-53; uses F-28/F-31/F-32 as applicable |
| UC-15 | Organize Workbench Materials | Workbench User | F-54; uses F-28/F-31 |

Lifecycle goal groupings and identities UC-01–15 are confirmed at this modeling depth. Operand selection and direct normalized input are reusable interaction paths, not mandatory acquisition or persistence steps. No mandatory end-to-end sequence is implied.

## Actor–goal catalog — Domain-assisted Workbench

UC-16–17 retain the actor-goal outcomes identified for the owner-confirmed integrated product direction and are elaborated in the detailed scenarios below. UC-18 remains a proposed actor goal only. The detailed models do not amend UC-01–15, create a new capability or select an implementation.

| ID | Actor goal | Principal actor / context | Desired observable outcome | Basis |
|---|---|---|---|---|
| UC-16 | Inspect Domain Associations | Workbench User (EA-06/EA-07) | Understand which known resources, deployments, application profiles and directed interactions are associated with selected communication coverage, including complete, partial, multiple/conflicting and unresolved associations. | PG-10, OS-05, CAP-07 using CAP-01/02 knowledge; candidate W10/R24–R26. |
| UC-17 | Select Communication Coverage by Domain Context | Workbench User (EA-06/EA-07) | Obtain an explicitly selected communication subset based on available domain associations, while retaining visibility of unmatched or ambiguous coverage and without silently changing mathematical membership. | PG-10, OS-05, CAP-07 with CAP-06/12 operations. |
| UC-18 | Contribute Domain Knowledge | Relevant Resource/Deployment Steward (EA-01), Communication Profile Steward (EA-02), or Authorized Decision Maker (EA-05), according to the subject and authority | Supply or correct connectivity-relevant domain information, or submit it for the applicable authorized review/incorporation, so that later recognition and Workbench use can benefit from it. | PG-10, OS-03/05, CAP-01/02/07; applicable catalogue authority. |

These are distinct outcomes: inspect and interpret what is known (UC-16); obtain an explicitly selected coverage subset using that knowledge (UC-17); contribute or correct catalogue knowledge through applicable authority (UC-18). UC-16 does not imply UC-17, and neither implies UC-18. A working-artifact association is not an authoritative catalogue fact. UC-18 does not imply that an inferred or user-supplied association becomes an authoritative catalogue fact without applicable authority. Do not introduce a universal approval workflow.

Owner-confirmed working-artifact decision: associations maintained as part of a Workbench working artifact are stored within that artifact and are copied with it. They are not maintained in a separate global user-association store. This is a persistence/ownership boundary for the working artifact, not a decision that local associations are authoritative catalogue facts or that recognition results change catalogue state.

Owner-confirmed deferral: drafts have no modeled time-to-live, automatic expiry or automatic cleanup at this stage. Their lifecycle and any later manual cleanup (which may consider reference counts) are deferred; no retention policy, reference-count mechanism or cleanup workflow is introduced by this slice.

UC-16/17 define the semantic behavior of recognition, partitioning and user-selected associations without selecting a concrete matching algorithm, association schema, conflict-resolution engine, draft lifecycle, sharing model or implementation. Recognition remains distinct from authorization and mathematical membership. The Workbench remains usable for independent set operations without domain recognition.

## Workbench composition and domain-assisted operations

Owner clarification: the Workbench supports iterative, user-directed assembly of communication sets from fragments of multiple sources, not a prescribed linear workflow. Users can compare sets, reuse common or differing coverage, filter, combine, manually add or exclude coverage, and save selected intermediate or final results. The intended product also supports domain-assisted mass processing of otherwise anonymous address-based communication data.

Composition of owner-confirmed use cases: UC-06 derives coverage from one or more operands, including semantic filtering and manually supplied additions/exclusions. UC-07 makes matching and differing coverage available as reusable set values where requested. UC-12 represents direct creation of valid normalized input (including an empty value with defined interpretation), without mandatory source snapshots or persistence. It is not a new function; complete direct-value admission is shared by the applicable consuming functions. Any valid intermediate set can be reused without saving; transformations do not mutate inputs. The generalized construction scenario composes use cases, not a mandatory workflow or history entity.

Integrated scenario direction: take selected normalized sets, inspect full/partial/multiple/conflicting/unresolved associations with resources, application profiles, deployments and directed interactions using CAP-07 and CAP-01/02 knowledge; select an explicitly defined domain-relevant subset; contribute or correct missing knowledge through applicable authorized channels; then continue normal Workbench operations, saving or exporting when desired. Comparison with required/configured policy (CAP-05/06 and relevant CAP-08/09 context) is optional only where a separately justified actor goal requires it. UC-16/17 are elaborated as detailed target use cases below; UC-18 remains a proposed actor goal pending its own detailed modeling. This does not create a new CAP-12 responsibility.

Recognition and analysis findings are distinct from membership semantics. Domain-based selection must not silently include unrecognized portions or discard ambiguity. Recognition alone does not authorize communications, change coverage, or create authoritative catalogue facts. UC-16 requires scoped region-level provenance for domain-assisted partitions, but not a generic annotation engine, separately managed enriched-set entity, full transformation-history catalogue or cross-capability architecture. The current slice remains usable without domain recognition.

## Workbench product priority — owner-confirmed need and direction

The owner confirms the practical need for a complete, domain-assisted Communication Set Workbench based on decades of direct professional experience with ACL preparation and related network-policy tasks. This is owner-provided practitioner evidence and an accepted basis for further product analysis; no additional research to establish the existence or practical relevance of this need is required. The owner identifies the integrated Workbench as the current central and highest-priority product direction.

Immediate utility for iterative ACL preparation and bulk processing is expected to motivate users to contribute resource, application and other domain knowledge. Increased knowledge can improve recognition, filtering and construction, which in turn can increase Workbench utility and benefit adjacent capabilities. Distinguish the confirmed need and owner priority from the unmeasured extent of this feedback effect and the usability and efficiency of a particular implementation. Evaluation of these implementation outcomes is not a prerequisite for proceeding with modeling or establishing the product need.

Implication for delivery planning: distinguish a useful independent mathematical increment (CAP-06/12) from the prioritized integrated outcome (including applicable CAP-07 recognition and domain-assisted selection, supported by CAP-01/02 knowledge; CAP-05/08/09 where justified by concrete goals). Prioritize the minimum end-to-end domain-assisted workflow before unrelated capabilities; do not require complete catalogue population before first use. Unrecognized or ambiguous coverage remains usable with explicit limitations. Investigate low-friction knowledge contribution and reuse under applicable authority, not automatic acceptance of inferred facts.

The Workbench is a cross-capability product experience, not a proposal to merge capability responsibilities. Reconcile this owner direction with the canonical Product Roadmap and Goals as appropriate in subsequent product work. The accepted main baseline for UC-01–15, exact delivery selection and architectural commitments are not changed by this note. UC-16–18 are proposed additions for the next bounded modeling outcome.

## Detailed use cases — sources, acquisition and retrieval (owner-confirmed)

These use cases are independently usable. Applicable authority and F-15 accountability govern material actions and outcomes. Failure does not fabricate successful data or mutate unrelated retained facts. Exact grant model, event retention, acquisition mechanisms and physical storage are requirements/design matters.

### UC-01 — Manage Data Sources

- Goal / primary actor: Source Administrator maintains a reusable means of acquiring connectivity data. This is a lifecycle scenario family at the current modeling depth, not a mandatory sequence of CRUD actions.
- Preconditions: applicable authority. Trigger: need to register, inspect, modify or remove a source.
- Success guarantee: requested source lifecycle outcome is available; a registered source has stable identity and acquisition description.
- Minimal guarantee: rejected actions do not establish an invalid source or alter existing snapshots or their provenance.
- Main success scenario (registration): (1) actor supplies source description and acquisition information; (2) system validates applicable information and authority; (3) system registers source and provides its identity and description.
- Extensions: inspect an existing authorized source; modify its description for subsequent acquisitions; remove it from future use; reject invalid descriptions or unauthorized actions. A source may be registered without successful acquisition. Physical deletion versus deactivation/archiving is deferred.
- Constraints: source identity is not device identity; one-off submission requires no registration; source changes/removal do not rewrite or cascade-delete previous snapshots.
- Traceability: CAP-06.07, F-51, Connectivity Data Source and source/snapshot invariants in Domain Model, OS-01/05 as applicable.

### UC-02 — Acquire Source Data

- Goal / primary actor: Workbench User obtains retained raw source data. Supporting actors: ES-02/03 for supported direct exchanges.
- Preconditions: applicable authority and a means of providing data; registration and known format are not universal prerequisites. Trigger: need for new source data.
- Success guarantee: identities of successfully acquired retained raw snapshots, material acquisition context and outcome are available.
- Minimal guarantee: failed acquisition does not create a fictitious successful snapshot; independent successful snapshots and pre-existing snapshots remain unaffected.
- Main success scenario: (1) actor selects a reusable source or supplies data directly; (2) system obtains original content and available acquisition/source evidence; (3) system identifies independent logical snapshots; (4) system retains successfully acquired raw content unchanged under applicable conditions; (5) system provides snapshot references, context and outcomes.
- Extensions: unknown or unsupported format does not block raw retention; independent snapshot failures are reported without discarding other successes; multiple jointly meaningful artifacts can constitute one snapshot; repeated successful acquisition creates a distinct snapshot even for identical content; unavailable source or acquisition failure is explicit; unauthorized actions are rejected.
- Constraints: preserve acquisition-time provenance and distinguish original source, immediate provider, submitting actor, acquisition time and represented time where known; never silently combine independently registered sources into one raw snapshot. Normalization is independent (UC-04).
- Owner-confirmed: a manual submission may explicitly reference an existing registered source when justified, subject to authority and truthful provenance, without implying use of its configured acquisition means. Distinguish the submitted association from the actual acquisition mechanism and evidence. No registration or mandatory attribution for ad hoc submission.
- Traceability: CAP-06.08, F-27/28, Raw Data Snapshot, Source Context and source/snapshot invariants; S1–S5 when acquiring originals, OS-01/05.

### UC-03 — Access Source Snapshots

- Goal / primary actor: Workbench User finds, inspects and obtains authorized previously retained raw or normalized snapshots for use, or maintains user descriptions of eligible retained source materials to support later retrieval.
- Preconditions: applicable action-specific authority. Trigger: need for existing evidence, repeat processing, historical inspection or descriptive organization of an eligible retained material.
- Success guarantee: retrieval exposes the selected available snapshot and its material provenance/context without mutation; information about availability and limitations is truthful. An explicit authorized descriptive edit changes only the requested eligible user-maintained metadata, available for subsequent retrieval/discovery, not the subject's identity, content or captured provenance/context.
- Minimal guarantee: inaccessible or unavailable data is not substituted with a valid empty snapshot or unrelated data, and protected content is not disclosed. Rejected descriptive edits leave existing metadata, identity, content and captured provenance/context unchanged.
- Main success scenario: (1) actor supplies search or identification criteria; (2) system provides matching authorized snapshot descriptions and relevant context; (3) actor identifies a desired snapshot; (4) system provides the available snapshot for inspection or subsequent use.
- Extensions: no matching authorized data; requested snapshot unavailable; original raw content no longer available but normalized snapshot retained (provide normalized result and disclose reduced verifiability); access denied as applicable without exposing protected content. Direct reuse of already identified/available snapshots need not repeat search.
- Descriptive-edit extension (R08): (1) actor identifies an eligible retained raw/normalized snapshot or snapshot-qualified local object; (2) actor supplies an explicit name or description change as applicable; (3) system verifies subject availability, eligibility, action authority and validity of the requested metadata; (4) system establishes the descriptive edit and exposes the updated metadata for authorized subsequent retrieval/discovery. Reject unavailable, ineligible, unauthorized or invalid edits without changing existing metadata, identity, content or captured provenance/context. No save of a new Communication Set or collection membership is required. Retrieval alone does not edit anything. Exact eligible targets, metadata constraints and grants remain requirements decisions; applicable F-15 accountability is retained.
- Constraints: independent retention, immutable snapshot identity/content, historical provenance. Selection of individual ACL objects inside a normalized snapshot is elaborated separately as operand selection; retrieving a snapshot does not imply union of its ACLs or automatic normalization. Exact supported search criteria and retention periods remain requirements work.
- Traceability: CAP-06.08, F-28, Raw/Normalized Data Snapshot, Source Context and user-maintained descriptive metadata in Domain Model, R08, F-52 as a consumer of eligible updated descriptions, S4 and relevant reuse paths in S1/S2, OS-01/05.

## Detailed use cases — normalization and working input (owner-confirmed)

### UC-04 — Normalize Source Data

- Goal / primary actor: Workbench User obtains a faithful normalized interpretation of a selected source snapshot for a chosen semantic data type.
- Preconditions: available raw snapshot and applicable authority. Trigger: initial or repeated interpretation of raw evidence.
- Success guarantee: a successful complete result (including known empty semantics) is retained as a new immutable normalized snapshot with its interpretation basis, origin, context and limitations.
- Minimal guarantee: original content and prior successful results are unchanged; no usable partial or fabricated empty snapshot is published for a failed or absent result.
- Main success scenario: (1) actor identifies a raw snapshot; (2) system recognizes the format or obtains an explicit indication and establishes applicable interpretation choices; (3) actor identifies a supported normalization type; (4) system interprets all relevant data of that type, including necessary references, preserving separate object identities and context; (5) system automatically retains the complete successful result; (6) actor receives its identity, content/access and relevant context.
- Extensions: explicit format indication does not bypass validation; unresolved format/unsupported combination prevents successful normalization; distinguish complete nonempty, complete empty, established absence and interpretation failure; identify affected snapshot/type and relevant cause on failure; original unavailable prevents repeat normalization from that original; a repeat success creates a new logical snapshot; denied authority prevents protected processing or disclosure. A request to process multiple snapshots/types can compose independent instances of UC-04; no cross-instance atomicity or particular batch interface is implied.
- Constraints: semantic atomicity per raw snapshot and type per execution, including all relevant ACLs and referenced definitions; no implicit union of ACL objects; positive effective permitted coverage for ACLs; source coverage and interpretation completeness are distinct. See F-29/F-30 and Domain Model.
- Traceability: CAP-06.09, CAP-06.08 retention, F-28–30, Raw/Normalized Data Snapshot, Normalization Outcome, Source Context; S1–S5, OS-01/05.

### Reusable operand selection (UC-03 and applicable consumers)

The actor can inspect accessible normalized snapshot objects, including individual ACLs, using local object identity qualified by snapshot identity and material source/context information. Same-name ACLs in distinct snapshots are not automatically the same object. The actor can select one or several independently identified operands across snapshots. Selection does not union coverage, change source contents, or require named saving. A known empty ACL is selectable; absent or failed normalization is not a valid operand. Non-communication normalized types do not become Communication Sets merely by selection. UC-03 covers independent inspection/access; UC-05–08 and UC-11 reuse selection as needed without a mandatory separate interaction. This addresses the PR #208 S1/S2 local identity and context check; exact query criteria and presentation belong to requirements.

### UC-12 — Create Communication Set

- Goal / primary actor: Workbench User directly specifies a valid normalized communication value for immediate use.
- Preconditions: applicable authority; the actor can specify coverage and its material semantic interpretation. Trigger: need to construct a set without relying on source-native evidence or an existing operand.
- Success guarantee: the complete supplied value is admitted as a valid Contextualized Communication Set, available for further operations, explicit saving or conversion; an empty set is valid when its interpretation is determinate.
- Minimal guarantee: invalid, incomplete or unsupported membership semantics do not become a usable set or silently turn into wildcard/empty coverage; existing sets remain unchanged.
- Main success scenario: (1) actor specifies normalized communication coverage and available context; (2) system establishes the semantic interpretation, checks membership constraints and applicable authority; (3) system provides the valid contextualized working value.
- Extensions: actor supplies empty coverage with a defined semantic universe; redundant/overlapping descriptions are permitted where semantically valid; invalid or indeterminate coverage is rejected with a relevant explanation and may be corrected and resubmitted; source-native submissions instead use UC-02/04 as applicable. Unknown optional provenance is distinct from unknown membership conditions. Direct input does not establish a configured, observed or authorized fact by assertion alone.
- Owner-confirmed decision: admit only the complete valid submitted value; do not silently discard invalid fragments or widen/narrow coverage. An actor can correct the supplied content or explicitly submit a different valid subset. Admission is also a shared constraint of any consumer accepting direct input (UC-06/08/11 etc.); no mandatory separate invocation of UC-12 or persistence is imposed. No additional managed entity or top-level function is introduced.
- Traceability: CAP-12.01/.02 as applicable, F-32 independent direct-value construction and shared admission contract for F-31/F-33, Communication Set, Contextualized Communication Set, semantic universe and typed membership constraints, S6, OS-05.

### Normalization and direct-input adequacy checks (owner-confirmed)

These checks clarify the existing UC-04/UC-12 guarantees rather than introduce new capabilities or semantic rules.

| Case | Expected outcome |
|---|---|
| Raw configuration contains several ACLs; one ACL has an unresolved membership-affecting condition | No successful normalized ACL snapshot for that execution/type. Independently successful normalization of routing or other types, prior snapshots and raw evidence remain unaffected. |
| A source contains an identifiable ACL whose effective permitted coverage is empty | Successful normalization retains the identified ACL with a valid empty Communication Set and its context. |
| Interpretation establishes that the selected source contains no relevant ACL data | Explicit absence outcome, not a fabricated empty ACL or successful ACL snapshot. |
| Repeat normalization of unchanged raw data succeeds | A distinct immutable normalized snapshot is retained; previous successful results remain unchanged even if the new content is equal. |
| Interpretation is complete but automatic retention cannot be established | No claimed successful UC-04 outcome or fictitious retained identity; distinguish retention failure from semantic interpretation failure. Preserve raw evidence, prior results and independent successes. |
| Directly supplied normalized coverage is complete and valid, but source provenance is unknown | Admit the value with its known context and explicit limitations; do not fabricate source evidence or authorization. |
| Directly supplied value includes invalid or semantically indeterminate fragments | Reject admission of that complete submitted value with relevant diagnostics. The actor may correct it or explicitly request admission of a different valid value; no silent omission or substitution. |
| Directly supplied value is a known empty set in a determinate semantic universe | Admit a valid working value, without fabricating a source snapshot or requiring named saving. |

Atomicity is relative to the selected source snapshot and normalization type (UC-04), or the individual complete supplied value (UC-12), not all independent work in a batch. Direct input is a shared validity condition for consuming operations, not a mandatory separate interaction. UC-04 success includes automatic retention under F-28; the interpretation result and the availability of the retained entity are distinct facts. Neither use case requires a managed execution-history entity.

## Detailed use case — discovery (owner-confirmed)

### UC-13 — Discover Data by Content

- Goal / primary actor: Workbench User finds relevant retained artifacts or normalized objects without knowing their identity or location in advance; inspect matches and select data for further work.
- Preconditions: applicable read/search authority; relevant searchable data may or may not exist. Trigger: actor has a content criterion or question rather than a known operand.
- Success guarantee: matching authorized artifacts/objects are identifiable with relevant context and matching evidence or coverage; the actor can inspect and select whole objects or explicitly derive matching semantic fragments where supported.
- Minimal guarantee: protected data is not disclosed; no-match is distinguished from unavailable, unsupported or unevaluated content; no mutation or automatic union of found objects.
- Main success scenario: (1) actor defines search scope (including all eligible authorized retained data), search mode and criteria; (2) system evaluates applicable candidates; (3) system presents matches, material context and search limitations; (4) actor inspects matching content, refines criteria or selects one or more objects; (5) actor may use selected normalized values or explicitly derived matching subsets in subsequent use cases.
- Candidate search modes: metadata (source, time, type, context); source-native content (literal or supported structured predicates, including original rule text); normalized semantic fields and coverage relations (including overlap, containment and equality as applicable); combinations within defined semantics. Raw text matches are not proof of effective permitted coverage. Normalized semantic matching uses correlated communication semantics, not row-string equality or independent field projections. Search need not automatically normalize raw data. Unsupported, absent or failed normalization cannot establish absence of semantic coverage.
- Extensions: unknown or unsupported format, unavailable original, incompatible semantic universe, no matches, incomplete search coverage, unauthorized candidates, repeat/refine query. For semantic matches, reuse UC-06 to derive an explicitly requested fragment; whole-object selection and semantic fragment extraction are distinct. Preview means inspect relevant content and context, not a prescribed UI. No persistent search history, search index architecture, mandatory cross-type query grammar or new managed entity is selected.
- Scope: retained raw artifacts, normalized snapshots and their locally identified objects, and named Communication Sets as applicable. Domain-based filtering is an adjacent future CAP-07/08 scenario. Search across retained evidence is not a conclusion about current network state or policy authorization.
- Traceability: F-52 uses F-28/F-31 retrieval and F-32 semantic relations; CAP-06.08, CAP-12.01/.02; OS-05, PG-04/10. Corpus-wide discovery, native content search and normalized semantic matching are explicit functional responsibilities; no new capability or independently managed search entity.
- Status: owner-confirmed, including reference-set search and evaluation limitations elaborated below. Not a delivery commitment.

## Research adoption and discovery/exploration refinement (owner-confirmed)

Owner accepted [PR #209](https://github.com/lehater/napms-2/pull/209) research at [d9a0ec4f](https://github.com/lehater/napms-2/commit/d9a0ec4ff6caf19a3fd383ca72c6016c3fae1cec), integrated by [squash merge 6cc0bba](https://github.com/lehater/napms-2/commit/6cc0bba2024b09617ecd8c4051fe25db439d2edc); [consumer review](https://github.com/lehater/napms-2/pull/209#issuecomment-7730267980) ACCEPT with R209-01–03 nonblocking; [owner acceptance record](https://github.com/lehater/napms-2/pull/209#issuecomment-7730384691). Research is evidence, not normative requirements. Retain R01–R28 as analysis cross-reference and W1–W10 as candidate sufficiency scenarios alongside S1–S6. The current modeling baseline remains c6948e8d for accepted functional/domain semantics; integrating a research-only document does not amend them.

UC-13 refinement (R05/R18, W1): a reference Communication Set may be a search criterion; identify equivalent, containing, contained or overlapping eligible sets using applicable exact coverage relations. Direction of containment and scope of evaluation are explicit. Similar profile summaries do not establish equality. Return independently identifiable objects and match context; inspect/select whole objects or deliberately derive matching fragments through UC-06. Distinguish unevaluated/unavailable/incompatible data from negative matches. Access restrictions apply to previews, summaries and counts as well as payloads. Retain source-native text search separately from semantic coverage search.

### UC-14 — Explore and Profile Data (R06/R07/R23; owner-confirmed)

- Goal / primary actor: Workbench User understands the composition, characteristics and limitations of selected unfamiliar data, independently of a preformulated search predicate or intended transformation.
- Preconditions: accessible artifact, normalized object, named set or valid transient working value; applicable read/processing authority. Trigger: need to understand available data or assess its usefulness.
- Success guarantee: meaningful characteristics and available material context are accessible, with units, evaluation scope and limitations; actor can refine focus and choose content for subsequent operations.
- Minimal guarantee: inspection does not mutate input; inaccessible or unsupported characteristics are not fabricated; incomplete or sampled evaluation is not represented as exact full coverage; protected details are not disclosed.
- Main success scenario: (1) actor selects data; (2) system presents applicable composition characteristics and available source/interpretation context; (3) actor examines relevant dimensions or relationships; (4) actor refines focus, inspects relevant content or identifies a subset to derive explicitly through UC-06; (5) actor can conclude inspection or continue with selected data.
- Profile categories: representation (e.g. number of described regions); semantic coverage (address families, address/port ranges, protocols and applicable joint relationships); source context (assertion meaning, scope, source/observation time); interpretation/evidence limitations. Raw/native content inspection does not establish normalized coverage. Exact supported measures and units are requirements decisions. Region counts depend on representation, are not traffic frequency or set cardinality; marginal projections do not determine joint coverage. No obligation to enumerate elementary communications or introduce unrestricted statistics.
- Task-relative fitness extension (R07/R23, W3/W6): actor specifies intended use or explicit expectation; system exposes relevant available validity, context, completeness, time, provenance and comparability facts, including gaps and reasons; use applicable UC-07/06 exact relation/subset checks for specified coverage criteria. A valid set can be unsuitable for a task; system does not invent a universal quality score or establish policy compliance/reachability without the relevant capabilities and evidence. Independent invocation of inspection for a fitness question is supported; separate assessment UC only if a distinct outcome beyond inspection and explicit checks is demonstrated.
- Extensions: unknown or unavailable original; unsupported or not applicable characteristic; known empty set; partial or ambiguous context; exact result unavailable; actor changes focus. Distinguish an empty result from an unavailable measure. No generic per-region attribution, profiling engine architecture, mandatory history, new persisted profile entity or UI design.
- Traceability: R06/R07/R23, W2/W3/W6; OS-05; F-53 uses eligible F-28/F-31 data and F-32 relations where applicable, including independently available transient input. CAP-06.08 and CAP-12.01/.02 as applicable. Domain-based enrichment and contextual policy assessment remain adjacent responsibilities.

## Detailed use cases — organization and reuse of materials (owner-confirmed)

Research R08–R10 and review finding R209-02. Distinguish a fixed normalized value, a curated selection of references, a reusable query definition, and a repeatable procedure. None implies another. A collection addresses the independently meaningful goal of assembling and re-finding materials for a task without changing their content. This need is relevant to the Workbench's intended multi-artifact use, not merely a scale optimization.

### UC-15 — Organize Workbench Materials (R09; owner-confirmed)

- Goal / primary actor: Workbench User organizes and later reuses a task-relevant selection of materials without copying or combining their contents.
- Preconditions: applicable authority for collection management and access to selected materials. Trigger: actor wants to keep together useful materials from multiple sources or processing stages.
- Success guarantee: an independently identifiable named reference collection can be retrieved, inspected and used to identify its available members for subsequent work; membership and descriptive changes do not modify referenced values.
- Minimal guarantee: rejected actions do not alter protected objects, existing evidence or unrelated collections; membership does not grant read or processing authority or disclose restricted metadata.
- Main success scenario: (1) actor specifies a new collection name and optional description, or identifies an existing authorized collection; (2) actor selects one or more accessible retained artifacts/objects or named communication sets; (3) system records the chosen references under applicable authority; (4) actor can inspect and later retrieve the collection and select eligible members as independent operands or search scope.
- Extensions: remove or add selected references, rename or update description, inspect/list/retrieve collections, delete a collection without deleting members; an eligible object can belong to multiple collections without duplication. Empty collection is a valid organizational result, not an empty Communication Set. Unavailable/deleted/expired members must not be silently substituted; identify availability limitations without exposing protected identities or content. Search within a collection uses applicable UC-13 semantics and does not search implicitly related data beyond the stated scope. Transient values require explicit retention through UC-08 or other applicable lifecycle before they can be referenced for later reuse.
- Constraints: references do not imply common context, semantic compatibility, permission, lifetime extension, automatic union, or copied content. Local ACL references are qualified by snapshot identity. No hierarchy, nested collection, sharing model, persistent workspace/session or separate favorites feature is selected; favorites can be a special collection if needed. No procedure, saved query or working state is stored by implication. Exact naming, ownership, access, reference availability and retention rules remain requirements/domain elaboration.
- Traceability: F-54, Collection in Domain Model, F-28/F-31 member retrieval and availability, R09, W9, R209-02, OS-05 and owner-stated need to work with multiple task-relevant artifacts. No additional capability is committed.

### Descriptive organization (R08; owner-confirmed)

Support user-provided names/descriptions for eligible retained materials to make them recognizable and re-findable, including saved values (UC-08/10) and source/normalized evidence (UC-03 as applicable). User-maintained descriptions are distinct from captured immutable source context, asserted facts and normalized semantics; descriptive edits must not rewrite provenance or confer authorization. Source lifecycle descriptions remain UC-01. Exact eligible object types and authority to annotate are requirements and responsibility questions. No general arbitrary annotation engine or additional goal-level UC is proposed.

### Reusable criteria and procedures (R10/R22; owner-confirmed disposition)

A retained query/selection criterion would be distinct from both a fixed saved result and a curated reference collection: re-evaluation may produce different results as eligible data changes. Retaining a criterion would require explicit scope/binding, access and lifecycle semantics. Defer persistent saved query definitions until a recurring user task demonstrates benefit beyond UC-13 query refinement and UC-15 reference reuse; this does not preclude adjusting/reapplying criteria during current work. R22 procedure replay remains subsequent development, not implied by query or collection management. No general-purpose workflow automation or history entity is introduced. This is an owner-confirmed modeling disposition, not a permanent product exclusion or delivery commitment.

## Detailed use cases — coverage transformation and comparison (owner-confirmed)

Research R12–R19, R28, R209-01, W3–W5 and S1–S3/S6. Distinguish coverage-preserving representation changes, intentional derivation of coverage and determination of relations as independent actor goals. All use the accepted F-32 mathematical semantics. No new mathematical engine, arbitrary per-region attributes, procedure entity or managed intermediate lifecycle is implied.

### Shared guarantees and reusable operands

- Eligible operands are valid contextualized communication values: selected source-normalized ACL/observed data, named sets, direct valid input or previous working results. Collection membership (UC-15) selects references, not an implicit union. Selection of an artifact, selection of an entire normalized object and derivation of a semantic subset are distinct. Non-communication normalized content is not a set operand by mere selection.
- Establish applicable action authority and an unambiguous common semantic interpretation for operations requiring it. Distinguish mathematical compatibility from contextual comparability for real-world assertions. Reject incompatible/indeterminate semantics rather than coerce them or turn unavailable, invalid or failed inputs into empty sets. A known empty valid set is a legitimate operand and result.
- The intended operation and roles of operands determine coverage; original values and retained evidence are not mutated. Successful normalized result values are independently usable for subsequent derivation, restructuring, comparison, inspection, explicit saving and conversion. Do not require saving after every operation. Do not silently overwrite or consume an earlier available operand/result merely because it was reused. Working-value availability, interruption and explicit retention guarantees are defined in UC-08–10/R21; exact lifetime limits remain requirements work.
- Preserve material context and evidence limitations under F-32 and Domain Model. Derived or mixed coverage does not automatically inherit a uniform configured, observed, authorized or proposed assertion. A result can retain only justified attribution; where a portion's origin cannot be established, expose the limitation rather than infer a fact. Ordinary transformations do not require general region-level lineage; UC-16 defines a scoped exception for domain-assisted partitioning. No operation-history catalogue or authorization of traffic follows.
- Reject unauthorized processing/disclosure. A failed operation does not present a fabricated valid result or affect unrelated valid values. Explain relevant failure/limitation within permitted visibility. Distinguish unavailable data from an empty result or negative relation. Apply relevant F-15 accountability without introducing a general operation history entity.

### UC-05 — Restructure Communication Set

- Goal / primary actor: Workbench User obtains a more useful description of a selected valid communication set while retaining exact coverage.
- Preconditions: accessible valid operand, applicable authority and a defined representation-preserving transformation. Trigger: actor needs to eliminate redundancy, consolidate or decompose a representation.
- Success guarantee: result is a normalized communication value with exactly the original coverage in the applicable semantic universe and preserved material context; actor can use it independently without mutating the input.
- Minimal guarantee: original remains unchanged; no non-equivalent or incomplete result is represented as a successful restructuring.
- Main success scenario: (1) actor selects a set; (2) actor identifies desired restructuring intent; (3) system produces an equivalent description; (4) system provides the result and relevant limitations for inspection/use.
- Extensions: duplicate/redundant region elimination, compatible region consolidation or disjoint region decomposition; an already suitable or empty value may be unchanged in coverage and description; inability to ensure equivalence produces explicit failure. Independent batch restructuring of selected sets yields independently usable results and per-input outcomes.
- Constraints: semantic equality rather than row equality or count; no approximation, mandatory global minimum region count or mandatory particular canonical decomposition. Decomposition of a description remains one Communication Set; producing independently selected semantic subsets is UC-06.
- Traceability: CAP-12.02, F-32, Domain Model extensional semantics and context; S1, R16, W5, R209-01.

### UC-06 — Derive Communication Set

- Goal / primary actor: Workbench User constructs desired normalized communication coverage from one or more eligible operands, directly specified communications and/or a semantic selection criterion.
- Preconditions: valid accessible operand(s) as applicable, supported operation with explicit operand roles/criteria and compatible semantics, applicable authority. Trigger: actor needs new coverage or independently reusable fragments rather than a representation-only change.
- Success guarantee: result value(s) express exactly the intended operation under the applicable universe; each requested successful fragment is independently available with material context/limitations. Inputs and unrelated results are unchanged.
- Minimal guarantee: no silently narrowed, broadened, fabricated or implicitly combined result; invalid/missing required operand prevents a claimed complete result of the dependent operation.
- Main success scenario: (1) actor identifies operand(s) or specifies valid additional/excluded coverage; (2) actor defines derivation intent and relevant roles/criterion; (3) system establishes applicable semantics and evaluates the operation; (4) system provides normalized result(s) and material context; (5) actor can reuse, inspect, save, compare, further transform or convert selected results.
- Operation families: union or intersection of selected compatible operands; directed difference with an explicit base and exclusion operand(s) (base minus their union when that intent is selected); two-operand symmetric difference; semantic subset selection; manual addition/exclusion through union/difference with valid directly specified coverage. Direct set creation remains UC-12. For more than two operands, do not interpret an ambiguous request for "differences" as either parity symmetric difference or all non-common coverage without explicit intent.
- Separation extension (R14): select a criterion-defined subset B of A and derive the remainder C = A minus B. When requested as a complete split, B and C are disjoint and their union equals A. Both outputs are independently reusable; empty parts remain valid. Multiple groups of outputs are not assumed disjoint or exhaustive unless that contract is requested. No implicit priority, overlay or arbitrary region attribute processing.
- Other extensions: no matching coverage yields a valid empty subset; no change in coverage is a valid result when mathematically warranted; adjust criteria or select alternative operands and derive again; independent batch derivation applies the same defined intent to each eligible input, with separate outcomes. Explicitly distinguish selecting entire matching objects from deriving exact matching portions. Incompatible, unavailable or invalid input/criterion is an explicit failure of the dependent result.
- Traceability: CAP-12.02, F-32; UC-12 shared direct input validity; S2/S3/S6, R12–15/R19, W1/W4/W5, R209-01.

### UC-07 — Compare Communication Sets

- Goal / primary actor: Workbench User determines mathematical relations and relevant common/differing coverage between selected sets, optionally checking explicit coverage expectations.
- Preconditions: accessible valid operands, unambiguous relation/operand roles, common semantic interpretation, applicable authority. Trigger: actor needs to understand equivalence, containment, overlap, differences or conformance to a stated coverage condition.
- Success guarantee: correct relation findings, independently reusable requested coverage portions and material interpretation limits; no implicit change of operands. Mathematical findings are distinguished from contextual claims.
- Minimal guarantee: do not report false equality/non-overlap, empty differences or a conformance verdict when required semantics cannot be evaluated; do not mutate inputs or unrelated results.
- Main success scenario: (1) actor selects sets and comparison intent; (2) system establishes mathematical compatibility and exposes material context/comparability limitations; (3) system determines relevant equality, inclusion (direction explicit), overlap/disjointness and, as requested, common coverage and directed differences; (4) actor receives findings and can independently select derived coverage portions for reuse.
- Two-set decomposition: common A intersection B, A minus B, B minus A are pairwise disjoint and together equal A union B. Each may be empty. Symmetric difference is the union of the two directed differences. These are mathematical findings, not claims of missing or excessive authorized policy. Reuse UC-06 semantic operations; no second comparison algebra.
- Expectation extension (R28): actor specifies explicit coverage conditions (e.g. candidate includes required reference coverage and is disjoint from excluded reference coverage); system reports satisfied/not satisfied or not evaluable with reason, and can provide relevant violating coverage for reuse. Coverage conformance alone is not a policy, reachability or general data-quality verdict.
- Other extensions: equal coverage with different source context; compatible observed vs configured coverage can be compared mathematically while real-world conclusions remain limited; incompatible semantic universe, unavailable data or indeterminate criterion prevents the requested finding. One-reference-to-many comparison yields separately attributable comparison findings and requested fragments for each eligible pair; pairwise comparison of selected pairs is a composition of the same scenario, not an assumed all-pairs requirement.
- Traceability: CAP-12.02, F-32, Domain Model context/compatibility; S1/S2, R17/R18/R23/R28, W3/W5, PR #208 local-identity/context and comparability checks. Context-qualified enforcement/authorization reconciliation remains F-43 and adjacent CAP-05/08/09 where applicable.

### Multiple-input and multiple-output processing patterns (R209-01)

| Pattern | Example | Outcome and failure boundary |
|---|---|---|
| Many to one | Union selected compatible ACLs | One aggregate result requires all operands specified for that result; missing/failed operand is not silently omitted. Actor may explicitly change the input selection and request a different operation. |
| One to many | Compare a reference with each selected candidate | Independently attributable findings/selected fragments per comparison; a failed pair does not invalidate unrelated successful comparisons. |
| Independent batch | Restructure or derive from each selected ACL | One or more outcomes per independent invocation, associated with its input and requested intent; no automatic union or cross-input atomicity. |
| One to multiple results | Split an ACL by a criterion into matched and remaining coverage | Independently reusable portions with the stated completeness/disjointness contract. Do not claim a complete split when the contract cannot be established. |

A batch may combine supported operations, including previous successful normalization paths, but does not imply a stored recipe, scheduling, transactional grouping, automatic all-pairs comparison, automatic conflict resolution or a new mathematical operator. Exact supported invocation forms and scale/limits belong to requirements. Material failure conditions are attributable to the affected input or dependent operation; preserve independently successful outcomes.

## Detailed use cases — saved communication set lifecycle (owner-confirmed)

Research R20/R21/R23, W4–W6; F-31 and F-32; CAP-12.01/.02; OS-05; Named Communication Set and Contextualized Communication Set in the Domain Model. Distinguish an independently retained named snapshot from a valid working value, a source-normalized snapshot and a collection of references. Saving is an explicit retention decision, not a prerequisite for transformation, inspection or conversion.

### Shared guarantees — working values, retention and interruption

- During ongoing work, multiple valid inputs, independent results and alternative results remain individually selectable and reusable without mandatory saving. Using a value, producing another result, or failing a subsequent operation does not consume, replace or silently discard an earlier available value. Each independently usable output can be selected for saving; a group of results is not implicitly combined.
- Distinguish working-only values from successfully saved named entities and independently retained source snapshots. Make the current retention status and material loss boundary understandable before the actor relies on future availability. Do not promise retention based on mere inspection, use in a transformation, or selection into a collection.
- Before a supported user-initiated action that would discard available unsaved results, expose the impending loss and allow the actor to retain selected valid values, cancel the action or knowingly discard them. No warning is required when the action cannot cause such loss. An unsuccessful save does not count as retention and must not itself discard an otherwise available working value.
- A successful explicit save establishes independent availability across ordinary interruptions and later use, subject to applicable authority and explicit lifecycle/retention conditions. After unexpected interruption, the minimum recovery guarantee is retrieval of successfully saved values and other still-available retained evidence/collections. Unsaved working-only values may be lost; do not silently substitute reconstructed, stale or empty values. If an attempted save has an uncertain outcome, allow the actor to determine whether a retained entity exists before relying on it or retrying.
- Resuming from selected saved values and retained references permits new independent operations without recovering the exact previous interaction state, unsaved results, selection criteria or procedure. No mandatory persistent session, automatic intermediate saving, undo/redo, operation graph, recovery mechanism or exact working-value timeout is introduced. Exact lifetime bounds, resource limits and failure-recovery requirements remain to be specified; foreseeable loss during ongoing work must not be hidden.

### UC-08 — Save Communication Set

- Goal / primary actor: Workbench User explicitly retains a selected valid contextualized communication value for later independent retrieval and reuse.
- Preconditions: accessible valid selected value and applicable read/save authority. Trigger: actor identifies a useful intermediate or final value to keep.
- Success guarantee: a new independently retrievable Named Communication Set with stable identity, human-readable name, creation time, immutable coverage, determinate semantic interpretation and material captured context; optional user description. It remains meaningful and usable without its originating snapshots.
- Minimal guarantee: failure does not establish a fictitious successful save, replace another saved entity, alter the selected value or discard otherwise available working results. No incomplete or invalid set is published as saved.
- Main success scenario: (1) actor selects the exact value to retain, whether direct valid input, a source-normalized communication object, a previously saved value or a working result; (2) actor provides a name and optional description; (3) system validates applicable authority, value and naming conditions; (4) system establishes a distinct named entity with the selected contextualized value and its material provenance; (5) system reports successful retention and provides its identity and applicable context.
- Extensions: a valid empty set can be saved with its determinate semantic universe; independently save several explicitly selected values with their respective names/descriptions and separate outcomes; failed or uncertain retention is explicit and successful independent saves remain available. A previously saved value may be saved again under a new identity; equal coverage and equal names do not identify the same entity. Name validation/uniqueness rules are deferred, and a collision must never silently overwrite an existing entity. Direct input is subject to UC-12 admission.
- Constraints: no in-place replacement or managed version chain; saving a subset requires an already valid derived value (UC-06). Preserve assertion meaning, known material source identities, time/scope and evidence limitations without inventing regional attribution. Preserve essential captured context independently of live evidence references. User name and description are descriptive metadata, not source evidence or authorization. No physical copying or full derivation history is required.
- Traceability: CAP-12.01, F-31, F-32 result reuse, Named Communication Set, Communication Set Context; S6, OS-05, R20/R23, W4/W5/W6.

### UC-09 — Access Saved Communication Sets

- Goal / primary actor: Workbench User re-finds, inspects and obtains a selected named set for further work.
- Preconditions: applicable visibility/read authority. Trigger: need to reuse a previous result, including after interrupted work.
- Success guarantee: authorized saved entities are identifiable and the selected available immutable value is accessible with its current descriptive metadata, captured material context and known evidence-availability limitations, without transformation or reacquisition.
- Minimal guarantee: no disclosure of protected metadata/content; missing, removed or inaccessible values are not substituted with another identically named entity or an empty set. Retrieval does not mutate saved coverage or source evidence.
- Main success scenario: (1) actor identifies a saved entity directly or supplies applicable identification/descriptive criteria; (2) system provides authorized matching entities with sufficient identifying information to distinguish them; (3) actor selects one or more exact identities; (4) system provides the selected available values and context, including known limitations of inspecting originals; (5) actor can independently inspect, transform, compare, save another result or convert them under applicable authority.
- Extensions: no match, unavailable/deleted entity, insufficient authority, ambiguity of name or description, original snapshot expired or inaccessible, and independently selected multiple entities with separately attributable retrieval outcomes. Original unavailability may reduce verifiability but does not invalidate retained set semantics or change the historical context. Distinguish a known limitation from a claim that original evidence is accessible. Collection members may provide references for selection (UC-15); content discovery and profiling remain UC-13/14.
- Constraints: names are not identity or equality; access to a saved value does not grant access to restricted originals or collections, and context disclosure remains subject to applicable authority. No requirement to recover previous query criteria, transient values or an entire work session.
- Traceability: CAP-12.01, F-31 and F-32 consumers; Named Communication Set, independent retention; S6, OS-05, R20/R21/R23, W6.

### UC-10 — Manage Saved Communication Sets

- Goal / primary actor: Workbench User maintains the descriptive identity and independent availability of saved sets.
- Preconditions: applicable authority for the selected entity and lifecycle action. Trigger: actor needs to make a set recognizable or remove a no-longer-needed retained result.
- Success guarantee: requested authorized name/description change or explicit deletion is effective for the identified entity; unrelated values, retained evidence and collections are not mutated by implication.
- Minimal guarantee: rejected actions do not alter retained entities, provenance or unrelated materials; do not report deletion or metadata changes as successful unless established.
- Main success scenario (descriptive edit): (1) actor selects the saved entity by identity; (2) actor specifies a new name and/or description; (3) system validates authority and applicable descriptive constraints; (4) system updates only the selected descriptive metadata and reports the outcome.
- Deletion extension: actor identifies the saved entity and explicitly requests deletion with material loss consequences made clear; system checks applicable authority/constraints, ends independent availability of that entity and reports the outcome. Where applicable and authorized, disclose known affected collection references without revealing protected relationships. A mere removal of a collection reference is not deletion of its target. Subsequent collection use must expose unavailable membership as in UC-15, without implicit substitution or misleading completeness; exact reference cleanup/retention policy is deferred. Do not delete the collection or its other members, originating evidence, other named sets or independently available derived values. A working reference that relies on the deleted entity need not keep its payload available.
- Other extensions: rejected name/description, denied authority, already unavailable entity, explicitly selected independent batch metadata edits/deletions with per-entity outcomes and preservation of unrelated successes. A request to change coverage or captured context instead derives a new valid value and saves a new entity via UC-06/08 or UC-12/08. No implicit content replacement, restore/trash obligation or cascading dependency deletion.
- Constraints: stable identity and creation time, immutable contextualized value until deletion; descriptive edits never rewrite provenance or confer traffic authorization. Applicable F-15 accountability is distinct from a mandatory operation-history or versioning entity. Physical erasure, name uniqueness and exact lifecycle restrictions are requirements matters.
- Traceability: CAP-12.01, F-31; Named Communication Set, UC-15 Collection reference semantics; R08/R09/R20/R23, W6, OS-05.

### Candidate adequacy checks and follow-up

- Save only one of several independent split/comparison outputs; continue using the unsaved outputs during ongoing work. A new operation or failed save must not overwrite those values (W4/W5).
- Save a source-derived ACL with material context, later expire the raw and normalized originals, retrieve the named value and use it in a new operation. Known evidence unavailability is visible; coverage and captured context remain unchanged (W6).
- Rename a saved set and edit its description; collection references still resolve by stable identity. Explicit deletion ends retrieval of that entity; a collection exposes the unavailable member and other saved/derived values remain independently usable.
- Before intentionally leaving work that would lose working-only values, the actor can save selected values or knowingly discard them. After an unexpected interruption, resume from successfully retained checkpoints; recovery of the complete former work state is not promised (R21).
- F-31 and the Named Communication Set definition cover the core lifecycle. Shared working-value guarantees, user-maintained descriptions and Collection reference semantics are reconciled in the Functional Model and Domain Model. Exact lifetime bounds and recovery mechanisms remain requirements work; no persistent session capability or entity is required. No change to accepted OpenSpec obligations.

## Detailed use case — external representation (owner-confirmed)

### UC-11 — Export Normalized Data

- Goal / primary actor: Workbench User obtains a faithful supported external representation of selected normalized semantic content for independent external use. External Domain Client may consume the equivalent authorized outcome.
- Preconditions: accessible valid normalized subject, applicable read/export authority, selected target representation format and any interpretation parameters necessary to establish faithful conversion. A source snapshot, named saving, restructuring, recognition or policy authorization is not a universal prerequisite. Trigger: actor needs selected normalized content in a representation usable outside the Workbench.
- Success guarantee: the actor obtains the requested representation in the specified supported format, with established semantic equivalence to the selected subject under the applicable interpretation and with material context and evidence limitations available. Inputs remain unchanged.
- Minimal guarantee: do not report success or deliver a usable non-equivalent partial representation when the requested conversion cannot be established. Explain material failure conditions within applicable visibility. Failure does not alter source evidence, saved entities, working values or independently successful conversions.
- Main success scenario: (1) actor selects the exact normalized subject; (2) system identifies applicable supported representation choices and necessary parameters; (3) actor specifies the target format and applicable parameters; (4) system establishes authority, validity and the target interpretation, and produces a semantically equivalent representation; (5) system makes the successful result available for external use with relevant interpretation context and evidence limitations.
- Subject selection: a valid source-normalized object, directly supplied valid normalized data where supported, a retrieved named set or a transient working result may be converted. Selection of several objects does not imply semantic union or reinterpretation as one object. Selection of a subset of a Communication Set requires explicit valid derivation through UC-06. Collection references are a means of selecting eligible subjects, not an exportable Communication Set by themselves. Raw source retrieval remains UC-03; unsupported or failed normalization is not a valid conversion input.
- Semantic contract for Communication Sets: the coverage represented under the target interpretation must equal the complete selected coverage in the applicable compatible semantic universe, including direction, joint address/traffic correlations and all membership-affecting constraints. Different decomposition, ordering or native syntax is acceptable only when equivalent. Where the target has ordering, actions, defaults, wildcard or other membership-affecting conventions, account for them in establishing equivalence. Do not equate syntactically valid output with semantic success. A valid empty set may be converted if the target interpretation represents empty coverage exactly; an empty file or omitted ACL does not by itself establish that meaning. No required target format, algorithm, canonical decomposition or minimum rule count is selected here.
- Context contract: preserve the relevant semantic interpretation and make material source/assertion context and evidence limitations available with the outcome, even when the target syntax cannot encode such descriptive information. A limitation of descriptive metadata encoding is distinct from an inability to express membership semantics. Do not invent observations, applicability or authorization, or silently change the intended scope. Exact representation of accompanying context is requirements/design work.
- Extensions: target format/type combination unsupported; target cannot express the selected semantics; necessary interpretation parameters unresolved; authority denied; selected input unavailable or invalid; representation production or delivery fails. Distinguish invalid input, unsupported conversion and failed delivery from successful empty coverage. The actor may choose a different supported format or explicitly derive a different valid subject and request another conversion, without describing the latter as equivalent to the original. Independently export multiple selected subjects with separately attributable outcomes, preserving unrelated successes. A requested single aggregate representation is successful only if it faithfully expresses all required selected content under its stated interpretation; no silent omission or implicit union.
- Constraints: export is not source-native round-trip reconstruction, source normalization, semantic restructuring as a user goal, deployment instruction preparation, policy reconciliation, device configuration execution or proof of reachability/authorization. For other normalized data types, equivalence is defined by the respective type semantics, not Communication Set algebra. Apply relevant F-15 accountability; no managed export entity, persistent export history, mandatory save, delivery mechanism or external system integration is introduced. Existing F-42 and accepted policy-export obligations (including scoped authority, coherent evaluation, provenance and incomplete materialization) are unaffected and must not be bypassed through general conversion.
- Traceability: CAP-06.10, F-33; F-28/F-31/F-32 and UC-12 as applicable input paths; Representation Format, External Representation, Conversion Outcome and Communication Set Context; S1/S2/S3/S6, OS-05, R27, W8.

### Candidate adequacy checks

| Check | Expected outcome |
|---|---|
| Export an optimized ACL (S1) | Target interpreted coverage equals the selected optimized coverage; original source and working set unchanged. |
| Export a union derived from different sources (S2) | Exact selected union, with material mixed-source limitations available; no claim that the union is configured on a device. |
| Export observed or manually specified coverage (S3/S6) without saving | Valid selected coverage can be represented directly where supported; no fabricated source evidence or authorization and no named entity created by implication. |
| Target cannot express a membership-affecting condition | Explicit inability; no broadened/narrowed usable export, even when most of the selected coverage is representable. |
| Export known empty coverage | Faithful empty-coverage representation or explicit inability; never substitute absence of output for semantic success. |
| Convert several independently selected values | Separate attributable outcomes; an unsupported subject does not invalidate independently successful conversions. No implicit union. |

F-33 and the accepted conceptual model already support this goal. No new capability, function or independently managed entity is justified by these scenarios. Supported formats, data-type coverage, exact context delivery, resource limits and verification criteria remain requirements work.

## Integrated conceptual sufficiency review — owner-confirmed allocation

This is a coordinator-side static review of the owner-confirmed use cases, the accepted functional/domain baseline and PR #209 research. Coverage means that a scenario has a coherent conceptual path at this modeling depth, not implementation, performance, requirements or empirical usability verification. The upstream refinements below are owner-confirmed and incorporated in the companion Functional Model and Domain Model and integrated through [PR #210](https://github.com/lehater/napms-2/pull/210) after independent ACCEPT and coordinator verification of UC210-01/02.

### Original domain scenarios

| Check | Use case composition (illustrative, not mandatory workflow) | Assessment |
|---|---|---|
| S1 Optimize one ACL and convert | UC-02/04, UC-03 local ACL selection, UC-05, UC-11 | Covered: snapshot-qualified object identity, exact coverage preservation, faithful export; no mandatory save. |
| S2 Combine two ACLs and convert | UC-03 selects distinct contextualized operands, UC-06 union, optionally UC-07 comparison, UC-11 | Covered: common semantic universe, no implicit union of all ACLs, mixed-source assertion limitations and contextual comparability distinct from mathematical compatibility. |
| S3 Derive coverage from observed traffic | UC-02/04, UC-03, optionally UC-06/11 | Covered: observed scope and period retained; no inferred authorization or unobserved traffic. |
| S4 Repeat normalization without reacquisition | UC-03/04 | Covered: available raw original, distinct successful retained results, explicit unavailability if original expired. |
| S5 Independent routing success and ACL failure | UC-04 independently per selected type | Covered: atomic interpretation by snapshot/type, independent outcomes, absence distinct from empty and failure. |
| S6 Direct valid normalized input | UC-12, UC-05/06, UC-08/09, UC-11 | Covered: complete value admission, determinate empty value allowed, independent saving/retrieval/export, no fictitious source. |

The two PR #208 follow-up checks (local ACL identity/context and mathematical vs contextual comparability) are addressed by UC-03 operand selection and UC-06/07 respectively. No further mathematical model change is justified by S1–S6.

### Workbench sufficiency scenarios

| Check | Use cases | Assessment |
|---|---|---|
| W1 Discover relevant content and choose exact subject | UC-03/13/06 | Covered conceptually; F-52 and UC-13 explicitly define discovery responsibility. |
| W2 Characterize unfamiliar data | UC-14 | Covered conceptually; F-53 and UC-14 explicitly define profiling responsibility. |
| W3 Compare with context limitations | UC-07/14 | Covered; no unsupported real-world conclusion. |
| W4 Construct from selected fragments and direct input | UC-03/06/07/12 | Covered; non-destructive intermediate reuse. |
| W5 Reuse separate results and restructure exactly | UC-05/06/07/08 | Covered; working-value guarantees apply. |
| W6 Save, re-find and reuse after source expiry | UC-08/09/10/14 | Covered conceptually; descriptive metadata and shared availability guarantees aligned in F-28/F-31/F-32 and Domain Model. |
| W7 Distinguish invalid, absent, empty, inaccessible and unevaluated data | UC-02/03/04/12/13; independent outcomes throughout | Covered conceptually; preserve distinct interpretation, retention and delivery outcomes. |
| W8 Faithful external conversion | UC-11 | Covered; failure rather than non-equivalent output; no change authorization. |
| W9 Reuse task materials at corpus scale | UC-03/09/13/15 | Curation goal covered through F-54 and Collection. Actual adequacy at realistic scale remains to be validated; persistent search criteria deferred. |
| W10 Integrated domain-assisted work | UC-16/17 and F-06/F-32; reuse UC-05–15 where applicable | Recognition and domain-context selection are now elaborated; UC-18 knowledge contribution and broader integration remain separate scope. |

### Research goal disposition

- Current scope: R01–R09, R11–R20, R27–R28 have corresponding modeled goals/guarantees. R08 descriptions and R09 curation are reconciled in the companion models; this is goal coverage, not exhaustive requirement coverage.
- R21: minimum recovery through saved checkpoints and explicit loss boundaries is covered by UC-08–10; exact recovery of unsaved state is deferred. R23: material evidence/context and limitations are covered by UC-03/04/06–11/14; UC-16 adds region-level source attribution only for domain-assisted partitioning. Full transformation history remains deferred.
- R10/R22: persistent criteria and reusable procedures remain owner-confirmed deferrals. R24–R26: domain recognition and selection are now elaborated through UC-16/17 and F-06/F-32; this does not add a generic annotation capability to CAP-12. Preserve the accepted research report as historical gap-analysis evidence; this update changes its downstream disposition, not the research itself.

### Catalog and cross-cutting integrity

The 17 detailed goals UC-01–17 have unique IDs, one primary actor role each, distinguishable outcomes and explicit validity/exception boundaries; UC-18 remains a proposed distinct goal. Retrieval of a known or metadata-identified object (UC-03/09), corpus discovery by criteria (UC-13), characterization of selected data (UC-14), reference curation (UC-15), direct input (UC-12), semantic derivation (UC-06), domain association inspection (UC-16) and domain-context selection (UC-17) remain separate outcomes. UC-01/10/15 retain lifecycle scenario families at the selected depth; their extensions do not imply mandatory sequential CRUD actions.

Apply action-specific authority and applicable F-15 accountability across the entire catalog, including acquisition, search, preview, counts, profiling, operations, save, description editing, collection membership and export. A reference, result, collection or actor role confers no authority by itself; never disclose restricted content or metadata through derived findings or unavailable-reference diagnostics. Exact grants, audit event scope and retention remain requirements work. The accepted access-requests, access-decisions and policy-export obligations remain separate; no working-set operation establishes authorized access or bypasses them. Existing runtime/channel obligations are unaffected.

### Upstream reconciliation — owner-confirmed allocation, incorporated

| Finding | Functional Model refinement | Domain Model refinement |
|---|---|---|
| P1 — UC-13 cross-artifact discovery | Shared F-52: Discover Workbench Data. Evaluate authorized corpus scope and metadata/native/semantic criteria; return identifiable matches, evidence and evaluation limits. Reuse F-28/F-31 retrieval and F-32 relations. | No additional managed entity; distinguish matched artifact identity from selected coverage. |
| P1 — UC-14 characterization | Shared F-53: Profile Workbench Data. Characterize selected raw/normalized or working data, with meaningful units and context/fitness limitations; reuse exact relation checks where applicable. | No persistent profile entity or new mathematical semantics. |
| P1 — UC-15 cross-artifact curation | Shared F-54: Organize Workbench Materials. Maintain named reference selections and expose authorized available members and limitations; do not own member contents. | Collection: independently managed identity, name, optional description and references to eligible retained raw/normalized snapshots, snapshot-qualified objects and named sets. No nested collections, implicit union, ownership of member content or lifetime extension. |
| P1 — R08 descriptive metadata | Extend F-28 and F-31 for authorized names/descriptions of eligible retained source materials and named sets; F-54 owns collection metadata. Discovery/retrieval may consume eligible descriptions. | User-maintained descriptions separate from immutable source/context facts. Named Communication Set description explicitly optional and mutable; eligible source artifact metadata does not change provenance or local object identity. |
| P1 — UC-04/12 validity and retention, UC-05–10 working-value guarantees | Clarify automatic-retention success in F-28/F-29, complete value admission as a shared constraint of applicable consumers, and independent working-result availability/loss boundaries in F-31/F-32. | Clarify value admission and availability distinctions; no managed working session, execution history or version chain. |

F-52–54 are owner-confirmed shared system-level functions (primary parent is the implicit system root) because each has a distinct result and operates across F-04/F-05 responsibilities. Their support of CAP-06/CAP-12 is many-to-many; do not misplace curation under set algebra, duplicate discovery/profile in both branches, or redefine F-13 contextual connectivity analysis as generic data inspection. No additional capability or artificial Workbench parent is needed at this depth. Existing functions retain identity and ownership of source data, named sets and mathematical operations; relevant functional relationships and scenario traceability are incorporated. Authority/accountability remain shared constraints, not new domain entities.

Collection references identify retained entities/objects, including local object identities qualified by snapshot identity. Their availability can change; collection access and member access are distinct. Removing a reference or deleting a collection does not delete members; deleting/expiring a member does not delete its collection or other members. Expose unavailable references within permitted visibility; exact cleanup/retention, eligible metadata targets, grants and naming rules remain requirements questions. No automatic persistence of transient values follows from collection membership.

These allocations are incorporated as accepted target refinements in the canonical Functional Model and Domain Model through PR #210. UC traceability references F-52–54 and Collection. Product Roadmap/Goals alignment for the integrated Workbench remains a separate product task.

## Detailed use cases — domain-assisted recognition and selection

The following elaborates the owner-confirmed integrated Workbench direction. UC-16 and UC-17 are separate actor outcomes. They reuse the accepted Communication Set semantics and existing domain knowledge; they do not add a capability, change catalogue facts, authorize traffic or require a linear end-to-end workflow.

### UC-16 — Inspect Domain Associations

- **Goal / primary actor:** Workbench User (EA-06/EA-07) understands which accessible domain subjects may describe selected communication coverage and can inspect or correct the associations retained with the working artifact.
- **Preconditions:** The actor can access a valid normalized Communication Set or selected ACL rule(s), and the domain knowledge needed for the requested inspection is available within the actor's authority. The selected coverage has a determinate semantic universe. **Trigger:** the actor wants to explain otherwise anonymous communication coverage using known resources, deployments, application profiles, roles or directed interactions.
- **Success guarantee:** The selected coverage is represented as an exact partition into pairwise-disjoint Communication Regions across the full joint communication space. Their union equals the selected input coverage. Source/destination and traffic correlations remain intact. Each region retains references to the originating rule(s). The system may identify and present multiple matching catalogue candidates during inspection. Candidate findings are transient inspection results; only the single user-selected catalogue association is retained in the working artifact. Each region can have at most one user-selected catalogue association, represented by one stable reference; it may also remain unassociated. The current attributes of the selected record are read from the catalogue when displayed; the working artifact stores neither copied attributes nor catalogue snapshots. The actor can accept, replace or remove the single association. The reference remains part of the working artifact and travels with a copy of it. Recommendations remain distinguishable from user choices and authoritative catalogue facts.
- **Minimal guarantee:** Inspection and partitioning do not mutate the input artifact's source rules or catalogue records, widen or narrow coverage, fabricate a domain fact, or imply authorization. Unsupported or indeterminate semantics are exposed as such; they are not treated as an empty set or a negative match. Unmatched and ambiguous coverage remains visible.
- **Main success scenario:**
  1. The actor selects one or more rules or another bounded portion of a working Communication Set and explicitly invokes domain-assisted recognition; processing the entire artifact is not required.
  2. At invocation, the operation reads the domain records currently accessible to the actor. The catalogue has an independent lifecycle: catalogue changes do not trigger, schedule or repeat recognition.
  3. The system compares each communication dimension only with catalogue data of the corresponding semantic type:
     - source and destination address dimensions are compared with current address realizations of ResourceEndpoints (and their Resources);
     - protocol and applicable port/traffic dimensions are compared with Traffic Set / TrafficClause data of InteractionRevisions.
     Related domain relationships, including ComponentDeployment links and directed Interaction participant roles, provide context for interpreting these separate matches; they do not manufacture a match for a dimension whose corresponding data is absent. An address match does not imply a traffic match, and a traffic match does not imply an address match. Missing or unknown dimension data is not treated as `any` or a wildcard.
  4. The system identifies candidate coverage and catalogue-record references independently for each applicable typed dimension. A match is evidence only of the corresponding typed coverage relation; it does not by itself identify a real-world participant, application or complete directed interaction.
  5. F-06 supplies these candidate coverage boundaries and their catalogue provenance to F-32. F-32 partitions the selected input jointly across the full communication space; it does not partition source addresses, destination addresses and traffic independently and then cross-multiply their projections.
  6. The system returns pairwise-disjoint regions whose union is exactly the selected input. For each region it retains the originating rule references and presents the applicable candidate records and their current attributes. Candidate findings are transient and are not persisted as associations. The actor may select at most one catalogue record for a region or leave it unassociated; the selected record's current attributes are resolved live rather than copied into the working artifact.
  7. Specificity recommendations compare only candidate coverage expressed in the same typed dimension and common semantic universe. A candidate whose applicable coverage is a strict subset of another comparable candidate's coverage is more specific. Equal or incomparable candidates at the highest applicable specificity remain alternatives; the system does not invent a winner or rank unlike dimensions against one another.
  8. The actor reviews the recommendations and may accept one, choose another candidate, replace or remove a previous association, or leave the region unassociated. At most one catalogue record may be associated with a region. Attributes from different source records are not combined into a synthetic bundle.
  9. The operation returns a working result without modifying the input artifact or catalogue. The actor's subsequent handling of that result follows the existing Workbench working-value, save, export and discard use cases; those actions are not part of the recognition operation.
- **Extensions and alternatives:**
  - No candidate matches a region: present it as unmatched relative to currently accessible domain knowledge; do not imply that the real-world subject is unknown.
  - One candidate matches: recommend a reference to its catalogue record and display its current attribute values; the actor may still reject or replace the recommendation.
  - Several candidates match: show all applicable candidates and their provenance. A more specific candidate outranks a broader one under the rule above; equal or incomparable candidates remain alternatives. The actor may select at most one candidate or none.
  - A referenced catalogue record contains missing or optional fields: present its current values as stored; do not fill gaps from another source. Catalogue completion or correction belongs to UC-18.
  - The actor changes a previous association: replace or remove the working-artifact association without changing the source record or other artifacts.
  - The actor processes several rules: the result remains attributable to each selected input; no implicit union of unrelated rules is required.
  - A candidate only partially overlaps an input rule: partition at the exact multidimensional boundary so the matched and unmatched portions can be inspected separately.
  - A catalogue record has no data for a relevant dimension, or only some dimensions match: retain the dimension-specific match or gap; do not infer missing dimensions or widen them to `any`.
  - The semantic universe, protocol interpretation or a required dimension is incompatible or indeterminate: do not claim a complete exact partition or successful recognition; expose the affected limitation/failure.
  - The catalogue changes after a run: do not rerun recognition automatically or alter an existing result. A new recognition result is produced only when the actor explicitly invokes the operation again; previous working values remain governed by existing Workbench lifecycle rules.
- **Constraints:** The partition is over joint Communication Set membership, not independent marginal address/traffic projections. Every region is disjoint from every other region in the full multidimensional universe, and all regions together preserve the selected coverage. No globally minimum region count or particular representation/algorithm is required. Recognition is an explicitly invoked operation over the selected artifact and catalogue state available at invocation; catalogue lifecycle events do not trigger it. Candidate matching is dimension-specific and type-compatible; related domain relationships provide interpretation context but do not fill absent dimensions. Candidate matches and recommendations are non-authoritative. The default recommendation uses specificity, not confidence scoring or a universal priority table. Each region has zero or one selected catalogue association, stored as a stable reference; many regions may reference the same catalogue record. Candidate matches may be multiple during inspection, but only the single user-selected reference is retained in the working artifact. Current attributes are resolved from the catalogue when displayed and are never snapshotted. Fields from different sources are not merged. Working-artifact associations are not a global association store, catalogue mutation, authorization, confirmed identity or a change to Communication Set membership. No separate enriched-set entity, general annotation engine, full transformation history or automatic catalogue approval is introduced.
- **Traceability:** PG-10; OS-03/05; CAP-01/02/07.01 and CAP-12.02; F-01, F-06 and F-32; UC-05/06/12; R24–R26 and W10. UC-18/F-34/F-35 govern contribution and authorized incorporation of missing or corrected catalogue knowledge.

### UC-17 — Select Communication Coverage by Domain Context

- **Goal / primary actor:** Workbench User obtains an explicitly selected Communication Set subset based on domain associations retained in a working artifact.
- **Preconditions:** The actor can access a valid working Communication Set and its domain-assisted partition/associations, or can invoke UC-16 to produce them. Applicable domain context and action authority are available. **Trigger:** the actor needs the communications associated with selected resources, deployments, profiles, interactions or other available domain subjects.
- **Success guarantee:** The system provides a valid independently reusable Communication Set whose membership is exactly the union of the regions selected by the actor. The selection criteria, the single selected association per region and unassociated regions remain understandable. Inputs and catalogue records are unchanged.
- **Minimal guarantee:** No region is silently included or excluded because it is unmatched, ambiguous or merely recommended. The system does not infer a unique subject from a non-unique association, mutate the input or imply that selected coverage is authorized or actually reachable.
- **Main success scenario:**
  1. The actor selects a working artifact containing domain associations and identifies the domain context of interest.
  2. The actor specifies one or more domain subjects whose selected associations should determine the selection.
  3. The system resolves the current catalogue records referenced by the retained single associations, identifies the partition regions whose associations satisfy that selection and exposes regions that remain unassociated. Candidate matches are not retained; if the actor needs to inspect current alternatives for an unassociated region, the actor invokes UC-16 again. If a referenced record is deleted or inaccessible, its reference remains identifiable as unavailable and is not silently replaced. A later catalogue edit does not retroactively change the partition boundaries or Communication Set membership; rerun UC-16 when recognition needs to reflect changed catalogue coverage.
  4. The actor explicitly decides how those regions participate; the system does not silently resolve ambiguity or treat a recommendation as an accepted association.
  5. The system derives the exact union of the selected regions using the existing Communication Set operations and provides the resulting valid Communication Set as an independently reusable working value.
  6. The actor may continue with ordinary Workbench operations, save the result through UC-08 or export it through UC-11 where applicable.
- **Extensions and alternatives:**
  - The actor selects one domain subject: include only regions associated with that subject under the selected association criteria.
  - The actor selects several domain subjects: include regions whose single selected association refers to any selected subject; overlapping coverage does not duplicate mathematical membership.
  - A region has multiple candidate matches but no selected association: invoke UC-16 to recompute and expose current alternatives; the user must select at most one record before that region can be selected by catalogue identity.
  - A region is unmatched or has no selected association: keep it visible as unselected coverage; the actor may explicitly include it through a separate coverage selection, but it is not included by implication.
  - The actor changes the selection criteria: derive a new independent result; previous inputs and results remain available.
  - No region satisfies the selection: return a valid empty Communication Set, distinct from unavailable or failed evaluation.
  - Associations are missing, inaccessible or semantically incompatible: expose the limitation; do not substitute a different source or claim a complete domain-based selection.
- **Constraints:** UC-17 is domain-context selection, not a second set algebra. Reuse UC-06/F-32 for exact derivation and preservation of the selected regions. A domain association is a working interpretation represented by zero or one stable catalogue reference per region, not a catalogue fact, authorization, reachability result or proof of ownership. Attribute values are resolved from the current catalogue state; historical values are not retained. If the referenced record is deleted or inaccessible, the unresolved reference remains visible and is not silently substituted. Unmatched and ambiguous coverage remains visible until the actor makes an explicit choice. Saving and export remain separate outcomes (UC-08/11); selection does not mutate or overwrite the source artifact.
- **Traceability:** PG-10; OS-05; CAP-07.01 and CAP-12.02; F-06 and F-32; UC-06/08/11/16; R24–R26 and W10.

## Modeling continuation

1. UC-01–15 detailed use cases — owner-confirmed; UC-16/17 domain-assisted recognition and selection are elaborated in the current bounded modeling change; UC-18 remains proposed.
2. Sources, acquisition and retrieval — owner-confirmed.
3. Normalization, source object selection and direct normalized input admission (UC-04/12) — owner-confirmed.
4. Discovery and exploration (UC-13/14), including task-relative fitness — owner-confirmed.
5. Minimal organization/curation (UC-15/R08) and disposition of reusable criteria (R10) — owner-confirmed; functional/domain responsibilities reconciled through PR #210.
6. Coverage transformation/comparison, separation, expectation checks and mass-processing patterns (UC-05–07, R209-01) — owner-confirmed.
7. Named set lifecycle and working-value availability (UC-08–10, R20/R21/R23) — owner-confirmed; automatic recovery of unsaved values after unexpected interruption is not a mandatory guarantee.
8. External representation (UC-11, R27/W8) — owner-confirmed.
9. Conceptual sufficiency review of S1–S6, W1–W10 and R01–R28 recorded above; owner-confirmed functional/domain refinements incorporated; independent review ACCEPT, with UC210-01/02 resolved by targeted coordinator verification.
10. PR #210 integrated; the bounded [System Requirements](workbench-requirements.md) were subsequently accepted and integrated through PR #211.
11. Domain-assisted recognition and selection (UC-16/17) — detailed target modeling proposed in this change; UC-18 contribution/disposition remains the next distinct modeling outcome. Follow the [current Product Roadmap](../product/roadmap.md) for continuation.

Apply the [follow-up domain review](https://github.com/lehater/napms-2/pull/208#issuecomment-7727822696) and [review addendum](https://github.com/lehater/napms-2/pull/208#issuecomment-7728054981): validate local ACL selection/context and mathematical compatibility versus contextual comparability in S1/S2. Defer attachment/applicability and required-versus-configured policy reconciliation to their consumers. UC-16/17 now define scoped region-level provenance for domain-assisted partitioning only. Preserve explicit normalization outcomes, direct-input validity, independent retention and applicable accountability. Change accepted upstream models only on demonstrated need.

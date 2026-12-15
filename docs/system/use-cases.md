# NAPMS-2 — Use Case Model: Communication Set Workbench

**Status:** DRAFT / PROPOSED — incremental modeling checkpoint. Actor grouping below is owner-confirmed; the candidate catalog and modeling conventions remain subject to review. Not a delivery commitment, architecture or amendment of accepted OpenSpec obligations.

**Source baseline:** [c6948e8d](https://github.com/lehater/napms-2/commit/c6948e8d5e31d08cfa341e4647c94457fcf17319), including accepted [PR #207](https://github.com/lehater/napms-2/pull/207) and [PR #208](https://github.com/lehater/napms-2/pull/208).

## Scope and method

System of interest: NAPMS-2, limited here to CAP-06.07–06.10 and CAP-12.01–12.02. Use the current [Vision](../product/vision.md), [Capability Map](../product/capability-map.md), [Operational Scenarios](../product/operational-scenarios.md), [System Context](system-context.md), [Functional Model](functional-model.md), [Domain Model](../domain.md) and [accepted specifications](../../openspec/specs/). The current product scope takes precedence over superseded target proposals in System Context and Functional Model; existing normative obligations remain effective.

Use actor goals and black-box use cases, following Alistair Cockburn, *Writing Effective Use Cases*. Model independent meaningful outcomes, main success scenarios, alternatives and exceptions, preconditions, trigger, success and minimal guarantees, domain constraints and traceability. Avoid UI, API and algorithm design. This is lightweight local tailoring, not a new engineering contract.

## Actors — owner-confirmed

| Role in this model | Existing context | Responsibility in scope |
|---|---|---|
| Workbench User | EA-06, EA-07 and other applicable authorized users | Obtain, interpret, inspect, transform, compare, save, reuse and convert suitable data and sets. |
| Source Administrator | EA-08, source-administration aspect | Manage reusable connectivity data sources. |
| Configuration Evidence Provider | ES-02 | Supply configuration evidence in supported direct exchanges. |
| Traffic Evidence Provider | ES-03 | Supply traffic observations in supported direct exchanges. |
| External Domain Client | ES-06 | Use equivalent authorized domain abilities programmatically. |

A person may play several roles. Existing System Context actors remain unchanged. Roles are not IAM grants. One-off submission does not require source administration. Manual submission is an exchange with the submitting actor; provider roles participate directly only when supported. External clients have no additional authority by virtue of their channel.

## Candidate actor–goal catalog — proposed

| ID (provisional) | Goal | Principal role | Functional basis |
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
| UC-12 | Create Communication Set | Workbench User | F-31/F-32 input admission; direct normalized input |
| UC-13 | Discover Data by Content | Workbench User | F-28/F-31/F-32 (candidate; coverage gap to review) |
| UC-14 | Explore and Profile Data | Workbench User | F-28/F-31/F-32 (coverage gap to review) |
| UC-15 | Organize Workbench Materials | Workbench User | Cross-artifact curation responsibility to resolve (R09) |

Lifecycle goal groupings and identities are provisional; distinct goals may be split when elaborating. Operand selection and direct normalized input are candidate reusable interaction paths, not mandatory acquisition or persistence steps. No mandatory end-to-end sequence is implied.

## Workbench composition and future domain-assisted operations

Owner clarification: the Workbench supports iterative, user-directed assembly of communication sets from fragments of multiple sources, not a prescribed linear workflow. Users can compare sets, reuse common or differing coverage, filter, combine, manually add or exclude coverage, and save selected intermediate or final results. The intended product also supports domain-assisted mass processing of otherwise anonymous address-based communication data.

Candidate catalog refinement (pending detailed review): UC-06 derives coverage from one or more operands, including semantic filtering and manually supplied additions/exclusions. UC-07 makes matching and differing coverage available as reusable set values where requested. UC-12 represents direct creation of valid normalized input (including an empty value with defined interpretation), without mandatory source snapshots or persistence. It is not a new function; validation responsibility remains to be elaborated. Any valid intermediate set can be reused without saving; transformations do not mutate inputs. The generalized construction scenario composes use cases, not a mandatory workflow or history entity.

Future cross-capability scenario (outside the current CAP-06.07–06.10 / CAP-12.01–12.02 analysis): take selected normalized sets, recognize full/partial/ambiguous/unresolved associations with resources, applications, deployments and interactions using CAP-07 and CAP-01/02 knowledge; optionally compare with selected comparable configured or required authorized coverage (CAP-05/06 and relevant CAP-08/09 context); inspect and filter by supported associations and analysis findings; derive a selected semantic subset and continue normal Workbench operations, saving or exporting when desired. See OS-05 and PG-10. This is a candidate integrated scenario, not an accepted extension of this stage or a new CAP-12 responsibility.

Recognition and analysis findings are distinct from membership semantics. Domain-based selection must not silently include unrecognized portions or discard ambiguity; exact selection criteria and handling of partial or conflicting associations require later analysis. Recognition alone does not authorize communications, change coverage, or create authoritative catalogue facts. No generic annotation engine, persistent enriched-set entity, mandatory region-level lineage, or cross-capability architecture is selected here. The current slice remains usable without any domain recognition.

## Workbench product priority — owner-confirmed need and direction

The owner confirms the practical need for a complete, domain-assisted Communication Set Workbench based on decades of direct professional experience with ACL preparation and related network-policy tasks. This is owner-provided practitioner evidence and an accepted basis for further product analysis; no additional research to establish the existence or practical relevance of this need is required. The owner identifies the integrated Workbench as the current central and highest-priority product direction.

Immediate utility for iterative ACL preparation and bulk processing is expected to motivate users to contribute resource, application and other domain knowledge. Increased knowledge can improve recognition, filtering and construction, which in turn can increase Workbench utility and benefit adjacent capabilities. Distinguish the confirmed need and owner priority from the unmeasured extent of this feedback effect and the usability and efficiency of a particular implementation. Evaluation of these implementation outcomes is not a prerequisite for proceeding with modeling or establishing the product need.

Implication for delivery planning: distinguish a useful independent mathematical increment (CAP-06/12) from the prioritized integrated outcome (including applicable CAP-07 recognition and domain-assisted selection, supported by CAP-01/02 knowledge; CAP-05/08/09 where justified by concrete goals). Prioritize the minimum end-to-end domain-assisted workflow before unrelated capabilities; do not require complete catalogue population before first use. Unrecognized or ambiguous coverage remains usable with explicit limitations. Investigate low-friction knowledge contribution and reuse under applicable authority, not automatic acceptance of inferred facts.

The Workbench is a cross-capability product experience, not a proposal to merge capability responsibilities. Reconcile this owner direction with the canonical Product Roadmap and Goals as appropriate in subsequent product work. The accepted main baseline, exact delivery selection, current use-case scope and architectural commitments are not changed by this note.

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

- Goal / primary actor: Workbench User finds, inspects and obtains authorized previously retained raw or normalized snapshots for use.
- Preconditions: applicable authority. Trigger: need for existing evidence, repeat processing or historical inspection.
- Success guarantee: selected available snapshot and its material provenance/context are accessible without mutation; information about availability and limitations is truthful.
- Minimal guarantee: inaccessible or unavailable data is not substituted with a valid empty snapshot or unrelated data, and protected content is not disclosed.
- Main success scenario: (1) actor supplies search or identification criteria; (2) system provides matching authorized snapshot descriptions and relevant context; (3) actor identifies a desired snapshot; (4) system provides the available snapshot for inspection or subsequent use.
- Extensions: no matching authorized data; requested snapshot unavailable; original raw content no longer available but normalized snapshot retained (provide normalized result and disclose reduced verifiability); access denied as applicable without exposing protected content. Direct reuse of already identified/available snapshots need not repeat search.
- Constraints: independent retention, immutable snapshot identity/content, historical provenance. Selection of individual ACL objects inside a normalized snapshot is elaborated separately as operand selection; retrieving a snapshot does not imply union of its ACLs or automatic normalization. Exact supported search criteria and retention periods remain requirements work.
- Traceability: CAP-06.08, F-28, Raw/Normalized Data Snapshot and Source Context, S4 and relevant reuse paths in S1/S2, OS-01/05.

## Detailed use cases — normalization and working input (proposed)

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
- Proposed owner decision: admit only the complete valid submitted value; do not silently discard invalid fragments or widen/narrow coverage. An actor can correct the supplied content or explicitly submit a different valid subset. Admission is also a shared constraint of any consumer accepting direct input (UC-06/08/11 etc.); no mandatory separate invocation of UC-12 or persistence is imposed. No additional managed entity or top-level function is introduced.
- Traceability: CAP-12.01/.02 as applicable, F-31/F-32 and F-33 direct input path, Communication Set, Contextualized Communication Set, semantic universe and typed membership constraints, S6, OS-05.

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
- Preliminary traceability: F-28/F-31 retrieval and F-32 semantic relations; CAP-06.08, CAP-12.01/.02; OS-05, PG-04/10. Current models do not explicitly define corpus-wide content discovery or source-native content search. Review functional coverage and minimally elaborate responsibilities if needed before acceptance; do not presume the existing models fully specify this behavior or create a new capability without demonstrated need.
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
- Traceability: R06/R07/R23, W2/W3/W6; OS-05; F-28/F-31/F-32 plausible responsibility bases, explicit descriptive characterization and transient input scope to be reviewed before model acceptance. CAP-06.08 and CAP-12.01/.02 as applicable. Domain-based enrichment and contextual policy assessment remain adjacent responsibilities.

## Detailed use cases — organization and reuse of materials (proposed)

Research R08–R10 and review finding R209-02. Distinguish a fixed normalized value, a curated selection of references, a reusable query definition, and a repeatable procedure. None implies another. A collection addresses the independently meaningful goal of assembling and re-finding materials for a task without changing their content. This need is relevant to the Workbench's intended multi-artifact use, not merely a scale optimization.

### UC-15 — Organize Workbench Materials (R09; proposed)

- Goal / primary actor: Workbench User organizes and later reuses a task-relevant selection of materials without copying or combining their contents.
- Preconditions: applicable authority for collection management and access to selected materials. Trigger: actor wants to keep together useful materials from multiple sources or processing stages.
- Success guarantee: an independently identifiable named reference collection can be retrieved, inspected and used to identify its available members for subsequent work; membership and descriptive changes do not modify referenced values.
- Minimal guarantee: rejected actions do not alter protected objects, existing evidence or unrelated collections; membership does not grant read or processing authority or disclose restricted metadata.
- Main success scenario: (1) actor specifies a new collection name and optional description, or identifies an existing authorized collection; (2) actor selects one or more accessible retained artifacts/objects or named communication sets; (3) system records the chosen references under applicable authority; (4) actor can inspect and later retrieve the collection and select eligible members as independent operands or search scope.
- Extensions: remove or add selected references, rename or update description, inspect/list/retrieve collections, delete a collection without deleting members; an eligible object can belong to multiple collections without duplication. Empty collection is a valid organizational result, not an empty Communication Set. Unavailable/deleted/expired members must not be silently substituted; identify availability limitations without exposing protected identities or content. Search within a collection uses applicable UC-13 semantics and does not search implicitly related data beyond the stated scope. Transient values require explicit retention through UC-08 or other applicable lifecycle before they can be referenced for later reuse.
- Constraints: references do not imply common context, semantic compatibility, permission, lifetime extension, automatic union, or copied content. Local ACL references are qualified by snapshot identity. No hierarchy, nested collection, sharing model, persistent workspace/session or separate favorites feature is selected; favorites can be a special collection if needed. No procedure, saved query or working state is stored by implication. Exact naming, ownership, access, reference availability and retention rules remain requirements/domain elaboration.
- Traceability: R09, W9, R209-02, OS-05 and owner-stated need to work with multiple task-relevant artifacts. Existing F-28/F-31 retrieval and F-32 consumers provide prerequisites, not ownership of persistent cross-artifact curation. Decide minimal functional responsibility before accepting model changes. If accepted, introduce a conceptual reference-collection entity with independent identity/lifecycle, separate from Named Communication Set; no architecture or new capability is committed.

### Descriptive organization (R08; proposed)

Support user-provided names/descriptions for eligible retained materials to make them recognizable and re-findable, including saved values (UC-08/10) and source/normalized evidence (UC-03 as applicable). User-maintained descriptions are distinct from captured immutable source context, asserted facts and normalized semantics; descriptive edits must not rewrite provenance or confer authorization. Source lifecycle descriptions remain UC-01. Exact eligible object types and authority to annotate are requirements and responsibility questions. No general arbitrary annotation engine or additional goal-level UC is proposed.

### Reusable criteria and procedures (R10/R22; proposed disposition)

A retained query/selection criterion would be distinct from both a fixed saved result and a curated reference collection: re-evaluation may produce different results as eligible data changes. Retaining a criterion would require explicit scope/binding, access and lifecycle semantics. Propose deferring persistent saved query definitions until a recurring user task demonstrates benefit beyond UC-13 query refinement and UC-15 reference reuse; this does not preclude adjusting/reapplying criteria during current work. R22 procedure replay remains subsequent development, not implied by query or collection management. No general-purpose workflow automation or history entity is introduced. This is a modeling recommendation, not an accepted delivery exclusion.

## Modeling continuation

1. Confirm actor–goal catalog, particularly distinct restructuring, composition and comparison goals.
2. Sources, acquisition and retrieval — owner-confirmed.
3. Normalization, source object selection and direct normalized input admission — proposed for owner review.
4. Discovery and exploration (UC-13/14), including task-relative fitness — owner-confirmed.
5. Minimal organization/curation (UC-15/R08) and disposition of reusable criteria (R10) — proposed for owner review; resolve functional/domain responsibility if accepted.
6. Elaborate set operations, independent fragment outputs, mass processing patterns (R209-01) and named set lifecycle; clarify working-value availability (R21) and context (R23).
7. Elaborate external representation.
8. Verify S1–S6 and research W1–W10 as applicable, authority/accountability, exceptions and traceability; reconcile demonstrated functional gaps.
9. Prepare a Draft PR for independent and owner review.

Apply the [follow-up domain review](https://github.com/lehater/napms-2/pull/208#issuecomment-7727822696) and [review addendum](https://github.com/lehater/napms-2/pull/208#issuecomment-7728054981): validate local ACL selection/context and mathematical compatibility versus contextual comparability in S1/S2. Defer attachment/applicability, required-versus-configured policy reconciliation and expanded region-level attribution to their consumers. Preserve explicit normalization outcomes, direct-input validity, independent retention and applicable accountability. Change accepted upstream models only on demonstrated need.

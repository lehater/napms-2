# NAPMS-2 — System Requirements: Communication Set Workbench

**Status:** DRAFT — target system requirements analysis; scope and working approach agreed with the owner. Not a delivery commitment, implementation inventory, architecture or amendment of accepted OpenSpec obligations.

**Source baseline:** [9d2fed64](https://github.com/lehater/napms-2/commit/9d2fed641a1e3620a0cd3a53aea266dfeb6c63a4). Functional, domain and use case foundations are integrated through [PR #207](https://github.com/lehater/napms-2/pull/207), [PR #208](https://github.com/lehater/napms-2/pull/208) and [PR #210](https://github.com/lehater/napms-2/pull/210); [PR #209](https://github.com/lehater/napms-2/pull/209) is research evidence. The [PR #210 independent ACCEPT](https://github.com/lehater/napms-2/pull/210#issuecomment-7739995371) and [targeted correction verification](https://github.com/lehater/napms-2/pull/210#issuecomment-7740685659) establish conceptual sufficiency for this bounded analysis.

## Purpose and scope

Define identifiable, necessary, verifiable target system obligations and verification criteria from the agreed product, functional, domain and behavioral models. Cover independent Communication Set Workbench responsibilities CAP-06.07–06.10, CAP-12.01–12.02, shared F-52–54, applicable F-25 and F-15, and UC-01–15. This is target system design, not an AS-IS assessment, gap analysis, comparison against completed work items, release or implementation planning. No technology, component, interface, data schema or algorithm is selected here.

Preserve mathematical semantics and material contextual distinctions; do not make recognition or authorization of represented traffic a prerequisite for technical processing. The integrated domain-assisted Workbench remains the owner-confirmed central product direction. W10 and R24–R26 require subsequent cross-capability modeling, including applicable CAP-07 and CAP-01/02 knowledge; do not merge capability responsibilities or require complete catalogues. Product Roadmap and Goals alignment belongs to separate product work before delivery selection.

## Basis and authority

- [Vision](../product/vision.md), [Capability Map](../product/capability-map.md), [Goals](../product/goals.md), [Operational Scenarios](../product/operational-scenarios.md) (especially OS-05, PG-04/10).
- [System Context](system-context.md), [Functional Model](functional-model.md), [Domain Model](../domain.md), [Use Cases](use-cases.md). The current accepted target scope prevails over superseded general target proposals.
- [Interactive Data Workbench Research](research/interactive-data-workbench.md), [Communication Set Algebra research at bca80a58](https://github.com/lehater/napms-2/blob/bca80a589712498869b12af439964e818ed8ef83/docs/system/research/communication-set-algebra.md) (open Draft PR #205; non-normative).
- [Accepted OpenSpec specifications](../../openspec/specs/) remain authoritative for their existing obligations. Identify conflicts with target intent explicitly; do not infer target constraints from experimental implementation, or silently amend existing obligations. No prototype backward compatibility or migration requirement.

## Representation and verification

Follow the [Engineering Profile](../engineering/README.md), applicable contracts and [Documentation Structure](../structure.md). Use lightweight requirements-engineering practice: an obligation expresses what the system must achieve, not how. Each requirement has a stable SR-CW-NNN identifier, a statement (SHALL or SHALL NOT for the proposed target obligation), basis references and verification criteria; add notes only for material constraints or unresolved parameters. Keep identity stable when meaning is unchanged; do not encode capability, release, priority or ordering in the identifier. Reuse shared guarantees and refer to domain invariants without replicating their definitions. Distinguish invalidity, evaluation limitations and operational failure; avoid arbitrary quantitative targets.

A block is DRAFT while being developed, PROPOSED for owner review, and ACCEPTED TARGET after explicit owner acceptance of its content. Document-wide status remains DRAFT until integrated sufficiency and acceptance. Accepted target requirements are design intent, not accepted OpenSpec obligations or commitments to deliver an increment. Subsequent OpenSpec changes, when authorized, may refine and operationalize selected target obligations. Avoid competing canonical statements: link to the applicable normative obligation once established. No OpenSpec change is introduced by this analysis.

Record immediate basis references to applicable F, UC, and named domain invariants or sections; use their existing upstream traceability where unambiguous. Check reverse coverage against CAP, PG, OS, F, UC, domain invariants, S1–S6, W1–W9 and applicable R01–R28 at integrated review. Justify gaps and deferrals, including W10. Verification criteria identify conditions and observable outcomes, not a mandatory test implementation.

## Modeling plan and checkpoint

| Block | Scope | State |
|---|---|---|
| SR-00 | Scope, artifact location, method and baseline | Accepted approach |
| SR-01 | Semantic correctness and data admission | ACCEPTED TARGET |
| SR-02 | Sources, acquisition, retention and normalization | ACCEPTED TARGET |
| SR-03 | Set creation, transformations, relations and batch operations | ACCEPTED TARGET |
| SR-04 | Working values and saved-set lifecycle | Next |
| SR-05 | Discovery, profiling, descriptions and Collection | Planned |
| SR-06 | External representation | Planned |
| SR-07 | Scoped authority and accountability | Planned; constraints apply throughout |
| SR-08 | Quality and operating conditions | Planned |
| SR-09 | Integrated adequacy and traceability review | Planned |
| SR-10 | Independent review, owner acceptance and integration | Planned |

Resolve open decisions at the dependent block: supported semantic and format/type combinations; acquisition initiation; mass-operation guarantees and bounds; naming, availability, retention and deletion; search and profiling scope; representation support; action authority and material audit events; realistic measurement conditions and quality targets. Do not select release support or quantitative thresholds by default. W9 requires later empirical validation.

For each bounded block, analyze sources, propose obligations and verification criteria, resolve material questions with the owner, record accepted content on the working branch and verify the change. Update upstream models only on demonstrated need. Do not map requirements to implementation tasks or assess completed work.

Completion requires sufficient coverage within the declared scope, unambiguous and verifiable obligations, resolved material contradictions, reverse traceability and visible remaining parameters/deferrals, preservation of accepted obligations, independent ACCEPT, owner acceptance and successful applicable checks before squash merge. No claim of implementation verification or empirical performance follows.

## SR-01 — Semantic correctness and data admission

**Status:** ACCEPTED TARGET — owner authorized continuation after discussion of SR-CW-001–008 and deferral of IPv6. This is target requirements design, not an OpenSpec amendment.

The [Domain Model](../domain.md) owns mathematical definitions and admissibility invariants. This block defines shared system guarantees; specific operations, normalization, storage, search, representation and authority are elaborated in subsequent blocks.

| ID | Requirement | Basis | Verification criteria |
|---|---|---|---|
| SR-CW-001 | The system SHALL ensure that the semantic universe and material interpretation of every admitted Communication Set remain unambiguously determinable throughout its availability and use. | Domain Model: typed protocol domains and semantic universe; F-29/31/32; UC-04/12 | Retrieve and reuse a retained set (including an empty set) with its determinate interpretation. If supported constructs change, the existing set retains its original meaning; no implicit change of coverage. |
| SR-CW-002 | The system SHALL admit only semantically admissible combinations of addresses, protocols, parameters and membership-affecting constraints under the applicable interpretation and supported semantic domain. | Domain Model: typed protocol domains; F-29/32; UC-04/12 | Reject reversed or out-of-domain port ranges and parameters inapplicable to the selected protocol. For supported port fields distinguish port zero, full-range coverage and unknown values; do not fabricate port coordinates for protocols without them. Unknown membership-affecting constraints are not unrestricted selectors. |
| SR-CW-003 | The system SHALL admit a directly supplied normalized Communication Set as a complete valid contextualized value or reject the submitted value with a relevant reason, without silently omitting invalid fragments or altering coverage. | F-32; shared direct-input admission for F-31/33; UC-12 | A submitted set containing one invalid fragment is rejected as a whole; correction or explicit resubmission of a different valid subset is permitted. Valid determinate empty coverage and valid coverage with unknown optional provenance are admissible without requiring source registration or named saving. |
| SR-CW-004 | The system SHALL interpret Communication Set coverage extensionally, independently of description order, region count, duplicates and overlaps, preserving joint correlations between the semantic dimensions. | Domain Model: extensional coverage and correlation; F-32; UC-05–07 | Different valid descriptions of equal coverage are mathematically equal. For distinct address pairs a1/a2 and traffic values t1/t2, sets {(a1,t1),(a2,t2)} and {(a1,t2),(a2,t1)} have equal projections but unequal, disjoint coverage. No Cartesian expansion of independent projections is introduced. |
| SR-CW-005 | The system SHALL evaluate requested semantic operations only under an established common interpretation of their operands, using an exact meaning-preserving mapping where differing semantic universes require one. | Domain Model: semantic universe; F-32/52; UC-06/07/13 | When a common interpretation cannot be established, the requested operation produces an explicit non-success outcome rather than a false equality, disjointness or empty result. Contextual comparability is assessed separately; compatible observed and configured sets may be compared mathematically without implying a real-world policy conclusion. |
| SR-CW-006 | The system SHALL provide a successful semantic operation result only when it exactly satisfies the requested operation semantics; inability to establish correctness SHALL be reported explicitly rather than as an approximate, incomplete, silently widened or narrowed success. | F-29/32/33; UC-04–07/11 | Restructuring preserves complete coverage; a requested directed difference contains exactly the base coverage not present in the exclusion coverage. An unrepresentable membership-affecting condition cannot yield a claimed equivalent result. Detailed operation and conversion guarantees are specified in their owning blocks. |
| SR-CW-007 | The system SHALL retain material assertion context and evidence limitations in applicable results, without inferring unsupported observations, configured permissions, authorization or reachability from mathematical coverage. | Domain Model: Source Context and Communication Set Context; F-28–33/52/53; UC-04–14 | Combining observed and configured coverage does not classify the entire result as observed or authorized. Unknown attribution remains unknown; mathematical difference between configured and observed coverage is not proof of safe removability. No mandatory per-region lineage is introduced. |
| SR-CW-008 | The system SHALL distinguish valid empty coverage, established absence of data, invalidity, unavailability and inability to complete semantic evaluation in applicable outcomes, subject to permitted disclosure. | F-28–32/52; UC-03/04/12/13; W7 | Exercise each condition independently: no unavailable, invalid, absent or unevaluated value is substituted with valid empty coverage; incomplete evaluation does not establish a negative semantic finding. No protected existence or content is disclosed through diagnostics. |

### Supported semantic scope

- IPv4 is mandatory for the current target Workbench requirements. IPv6 support is deferred, not a mandatory obligation of this slice. Preserve the existing typed address-family concept and family-independent set semantics; no implementation extension mechanism is prescribed.
- Unsupported IPv6 constructs must not be silently discarded or interpreted as IPv4. For a selected normalization type, if unsupported content prevents complete faithful interpretation within the requested semantic scope, the normalization fails under the existing snapshot/type atomicity rule. Raw evidence retention is independent of supported normalization.
- TCP/UDP source and destination port ranges and unambiguous protocol-only selectors remain the proposed core semantic coverage. Concrete supported protocol/condition and format/type combinations are to be resolved in SR-02 and SR-06; ICMP type/code remains a candidate, not an accepted support commitment. No exhaustive protocol catalogue or release selection is implied.
- The accepted mathematical domain (including inclusive numeric ports 0–65535 and applicability/unknown distinctions) is unchanged. No obligation to implement every concept the model can express follows.

### Block verification and traceability

The eight guarantees cover semantic admission, interpretation, extensional equality, exact operations, assertion context and distinct outcomes. They support S1–S6 and W3–W8 where applicable and form shared constraints for subsequent blocks. They do not replace the detailed obligations for normalization atomicity, set operation families, retention, search completeness, export or authority. No upstream semantic model or accepted OpenSpec specification is changed.

## SR-02 — Sources, acquisition, retention and normalization

**Status:** ACCEPTED TARGET — owner accepted SR-CW-009–022 and mandatory support for ACL and observed network communication data. Concrete source format and acquisition method support remains to be determined from practically relevant sources.

Scope: CAP-06.07–06.09, F-27–30/F-51, UC-01–04; Domain Model sections on connectivity data sources, raw and normalized snapshots, and Source Context. SR-01 semantic guarantees and applicable authority/accountability constraints apply throughout.

### Source management and acquisition

| ID | Requirement | Basis | Verification criteria |
|---|---|---|---|
| SR-CW-009 | The system SHALL support registration, inspection, modification and removal from future use of reusable data sources with stable identity. | CAP-06.07; F-51; UC-01; Connectivity Data Source | Register a valid source without acquiring data; retrieve and modify its description without changing its identity; remove it from future use. Reject invalid or unauthorized changes without changing existing state. |
| SR-CW-010 | Modification or removal of a registered source SHALL NOT modify previously acquired snapshots, their captured provenance or their independent retention conditions. | F-51/28; UC-01/02; source/snapshot invariants | Modify and remove a source with retained raw and normalized snapshots; their content, historical context and independent availability are unaffected by the source lifecycle action. |
| SR-CW-011 | The system SHALL support acquisition from registered sources and direct submission of source data without requiring source registration. | CAP-06.08; F-27; UC-02 | Acquire from a registered source and submit a one-off artifact without registration. An authorized explicit association of a manual submission with an existing source is distinguishable from acquisition through that source's configured means. |
| SR-CW-012 | Each successful independent acquisition SHALL establish an identifiable raw snapshot retaining original content unchanged and material acquisition-time provenance. | F-27/28; UC-02; Raw Data Snapshot and Source Context | Repeated independent acquisitions of identical content yield distinct identities. Jointly meaningful artifacts may form one snapshot; independently registered sources are not implicitly combined. Preserve known original source, immediate provider, submitting actor, acquisition time and represented time/scope, distinguishing unknowns and source assertions. |
| SR-CW-013 | The system SHALL preserve independent acquisition outcomes; a failed acquisition of one snapshot SHALL NOT invalidate other successfully acquired snapshots. | F-27/28; UC-02 | In an acquisition yielding multiple independent snapshots, fail one and retain the successful others. Report attributable outcomes without fabricating a retained snapshot for a failed acquisition. |
| SR-CW-014 | The system SHALL retain successfully acquired raw data independently of whether its format can be determined or its content normalized, subject to applicable security and retention conditions. | F-27–30; UC-02/04 | Acquire an artifact of unknown or unsupported format; original content remains available under its retention conditions. A later interpretation failure does not alter it. |

### Snapshot access

| ID | Requirement | Basis | Verification criteria |
|---|---|---|---|
| SR-CW-015 | The system SHALL support identification, retrieval and reuse of available authorized raw and normalized snapshots with their material context. | F-28; UC-03; S4 | Retrieve a specified retained snapshot by identity or applicable identifying criteria and access its content and context without mutation or reacquisition. Unavailable or inaccessible data is not substituted with unrelated or empty data. |
| SR-CW-016 | The system SHALL support unambiguous identification and independent selection of eligible objects within a normalized snapshot without implicitly combining them. | F-28/32; UC-03; reusable operand selection; S1/S2 | Select individual ACL objects, including same-name objects in different snapshots, by snapshot-qualified identity. Selecting several objects leaves them independently available and does not union their coverage. |

### Normalization

| ID | Requirement | Basis | Verification criteria |
|---|---|---|---|
| SR-CW-017 | The system SHALL establish or accept an indication of source format, validate its applicability and expose supported normalization types for that format. | F-29/30; UC-04; source format and normalized data type | Expose applicable supported type choices for a recognized format. An explicit format indication does not bypass validation; unresolved format or unsupported combinations prevent a claimed successful interpretation. |
| SR-CW-018 | The system SHALL interpret all relevant data of the selected type within the raw snapshot faithfully and completely, including necessary referenced definitions; incomplete interpretation SHALL NOT be published as a successful normalized snapshot. | F-29/30; UC-04; snapshot/type atomicity; SR-CW-002/006/008 | If one relevant ACL or required reference cannot be interpreted faithfully, fail that snapshot/type execution with attributable diagnostics identifying the snapshot, type and cause. Distinguish complete nonempty, complete empty, established absence and interpretation failure. Preserve separate object identities; interpretation completeness does not imply exhaustive source coverage. |
| SR-CW-019 | For ACL normalization, the system SHALL derive effective permitted coverage accounting for rule order, permit/deny actions, default action and applicable membership-affecting conditions. | F-29/30; UC-04; Domain Model snapshot invariants; S1/S2 | For a supported ordered ACL containing overlapping permit/deny rules and a default action, the positive normalized set equals its effective permitted coverage. An unrepresentable material condition fails normalization rather than being ignored. An existing ACL with no permits remains an identifiable object with valid empty coverage; absence of ACL data is distinct. |
| SR-CW-020 | The system SHALL support independent normalization of different data types of a raw snapshot and independent repeated normalization executions. | F-29/30; UC-04; S4/S5 | Repeat normalization without reacquiring available original data. Failure of one selected type does not invalidate independently successful types or earlier successful snapshots. Do not require normalization of another type as a universal prerequisite. |
| SR-CW-021 | The system SHALL automatically retain each successfully interpreted normalization result as a new immutable normalized snapshot; normalization SHALL NOT be reported as successfully completed unless retention is established. | F-28/29; UC-04; Normalized Data Snapshot and Normalization Outcome | Successful repeat interpretation yields a new retained identity even for identical content, preserving raw origin, type, interpretation basis, time and material context. If retention cannot be established, distinguish that outcome from interpretation failure; do not claim a retained identity or invalidate raw evidence or independent successes. |
| SR-CW-022 | Raw and normalized snapshots SHALL have independent retention lifecycles; unavailability of a raw original SHALL NOT invalidate a retained normalized result or change its captured historical context. | F-28; UC-03/04; Domain Model snapshot invariants; S4 | After expiry or deletion of an original, retrieve and reuse its still-retained normalized result with preserved historical provenance and an authorized indication of reduced verifiability. Re-normalization from the unavailable original cannot be claimed successful. |

### Supported data and remaining decisions

- ACL and observed network communications are mandatory normalization data types within this target Workbench scope. IPv4 support and semantic exactness follow SR-01. Concrete source formats, protocol/condition support combinations, and acquisition methods remain open pending identification of relevant operational sources; no vendor or protocol is selected by this block.
- Routing, interface and other normalized data types are not mandatory Workbench obligations at this stage. Their detailed semantics and support belong to analysis for the relevant consumers (including enforcement applicability). Independence of normalization by data type remains an obligation whenever multiple types are supported. S5 is a conditional cross-type adequacy scenario, not an implicit commitment to routing support in this slice.
- Acquisition initiation and scheduling, exact retention conditions, diagnostic detail beyond attributable outcomes, and eligible metadata edits remain to be resolved in their dependent blocks. No autonomous polling, physical deletion mechanism or retention duration is prescribed.

### Block verification and traceability

SR-CW-009–022 cover UC-01–04 core source lifecycle, acquisition, access and normalization outcomes, and support S1–S5, W1/W6/W7 and R01–04/R23 as applicable. UC-03 descriptive editing is elaborated with shared metadata requirements in SR-05. Retention and working-value lifecycle policy is elaborated in SR-04, authority and accountability in SR-07. No additional domain entity, implementation decision or OpenSpec obligation is introduced.

## SR-03 — Communication Set operations

**Status:** ACCEPTED TARGET — owner accepted SR-CW-023–042, including the four mass-processing patterns and stated scope boundaries.

Scope: CAP-12.02, F-32, UC-05–07/12; Domain Model sections on mathematical coverage and contextualized sets; R11–19/R28 and R209-01. The semantic guarantees in SR-01 and snapshot/object selection in SR-02 apply throughout. Authority and material context remain applicable without requiring recognition or authorization of represented traffic.

### Creation and operand use

| ID | Requirement | Basis | Verification criteria |
|---|---|---|---|
| SR-CW-023 | The system SHALL support direct creation of a valid Communication Set without mandatory source acquisition, source normalization or named saving. | F-32; UC-12; SR-CW-003; S6 | Directly supply complete valid normalized coverage, including determinate empty coverage; obtain an independently usable contextualized value without creating a source snapshot or named entity. |
| SR-CW-024 | The system SHALL support eligible normalized communication objects, saved sets, directly supplied valid sets and available intermediate results as operands for applicable operations. | F-28/31/32; UC-03/05–07/12 | Use each eligible input kind in an applicable operation; independently select multiple objects without implicit union. Selection of non-communication content or a Collection does not itself constitute a valid set operand. |
| SR-CW-025 | Set operations SHALL NOT modify their input values and SHALL make successful result values independently usable without mandatory saving. | F-32; UC-05–07; W4/W5 | Derive a result, reuse it in another operation and retrieve the original unchanged operands. Saving is optional; a subsequent failed operation does not mutate prior values. Availability bounds are addressed in SR-04. |

### Mathematical operations

| ID | Requirement | Basis | Verification criteria |
|---|---|---|---|
| SR-CW-026 | The system SHALL support union of selected compatible Communication Sets, including multiple operands. | F-32; UC-06; R13 | For two or more selected compatible sets, the result contains exactly the coverage present in at least one operand. Union with itself preserves coverage. |
| SR-CW-027 | The system SHALL support intersection of selected compatible Communication Sets, including multiple operands. | F-32; UC-06 | The result contains exactly the coverage common to all selected operands. Disjoint operands produce valid empty coverage. |
| SR-CW-028 | The system SHALL support directed difference with an explicit base set and one or more explicitly selected exclusion sets. | F-32; UC-06; R15 | The result contains exactly the base coverage outside the union of exclusions. Difference of a set with itself is empty; changing base/exclusion roles yields the corresponding directed result. |
| SR-CW-029 | The system SHALL support symmetric difference of two compatible Communication Sets. | F-32; UC-06/07 | The result contains exactly the coverage belonging to one but not both operands. Do not infer a multi-operand difference meaning from an ambiguous request. |
| SR-CW-030 | The system SHALL support derivation of an exact semantic subset of a set satisfying an explicitly defined supported selection criterion. | F-32; UC-06; R12 | Derive exactly the matching coverage, including partial regions when a criterion clips coverage. No match produces valid empty coverage. Selecting entire matching objects is distinct from deriving a semantic subset. |
| SR-CW-031 | The system SHALL support separation of a set into independently usable parts according to a specified condition, preserving the requested completeness and disjointness properties. | F-32; UC-06; R14 | For a complete split of A by a supported predicate, return B and A minus B, each reusable even if empty; their intersection is empty and their union equals A. Do not claim a complete split if its contract cannot be established. |

Manual addition and exclusion use union and directed difference with valid directly supplied coverage. No additional algebra or arbitrary region-attribute processing is required.

### Coverage-preserving restructuring

| ID | Requirement | Basis | Verification criteria |
|---|---|---|---|
| SR-CW-032 | The system SHALL support removal of duplicate and redundant coverage descriptions without changing represented coverage. | F-32; UC-05; R16 | Remove duplicate and wholly included redundant regions from a representation; the result remains mathematically equal to the original. |
| SR-CW-033 | The system SHALL support consolidation of compatible representation regions without changing represented coverage. | F-32; UC-05; S1 | Consolidate regions where an equivalent combined description exists; do not introduce uncovered combinations or eliminate covered values. |
| SR-CW-034 | The system SHALL support representation of a Communication Set by pairwise disjoint regions preserving its complete original coverage. | F-32; UC-05 | Restructure overlapping regions into a disjoint description of equal coverage. The result remains one Communication Set, not a collection of separate sets. |

No globally minimal region count, unique canonical decomposition, representation or algorithm is prescribed.

### Comparison and coverage expectations

| ID | Requirement | Basis | Verification criteria |
|---|---|---|---|
| SR-CW-035 | The system SHALL determine mathematical equality, directed inclusion, overlap and disjointness of compatible sets. | F-32; UC-07; R17 | Correctly distinguish equal coverage with differing descriptions, strict inclusion in each direction, partial overlap and disjointness. Inability to evaluate is not a negative finding. |
| SR-CW-036 | The system SHALL provide requested common and differing coverage of compared sets as independently usable Communication Sets. | F-32; UC-07; R14/R17 | For A and B provide requested intersection, A minus B and B minus A; the three parts are pairwise disjoint and their union equals A union B. Empty parts are valid. |
| SR-CW-037 | The system SHALL evaluate explicitly specified supported coverage expectations as satisfied, not satisfied or not evaluable, and provide requested violating coverage where determinable. | F-32; UC-07; R28 | Check inclusion of a required reference set and disjointness from an excluded reference set; when violated, provide the respective missing or overlapping coverage on request. Indeterminate semantics or unavailable required data produce a not-evaluable outcome with reason. |

Mathematical findings remain distinct from contextual comparability and conclusions about authorization, policy conformity or reachability (SR-CW-005/007).

### Mass-processing patterns

| ID | Requirement | Basis | Verification criteria |
|---|---|---|---|
| SR-CW-038 | The system SHALL support an aggregate result from multiple explicitly selected operands; success requires every operand specified for that result. | F-32; UC-06; R209-01 many-to-one | Request union of several sets with one required operand unavailable; no complete aggregate success is reported. An explicitly changed input selection may define a new operation. |
| SR-CW-039 | The system SHALL support comparison of a reference set with multiple selected sets, providing independently attributable comparison outcomes. | F-32; UC-07; R209-01 one-to-many | Compare one reference with three candidates; return separate findings and requested fragments per evaluable pair; failure of one comparison does not invalidate the other two. |
| SR-CW-040 | The system SHALL support application of the same specified supported operation to multiple independent input sets. | F-32; UC-05/06; R209-01 independent batch | Restructure or derive coverage from each selected set independently; do not implicitly union them or impose cross-input atomicity. |
| SR-CW-041 | The system SHALL support multiple independently usable outputs from one operation where its specified semantics require them. | F-32; UC-06/07; R209-01 one-to-multiple-results | Produce both parts of a complete split or requested comparison fragments; each result can be selected and reused separately. |
| SR-CW-042 | Mass-processing outcomes SHALL be attributable to their corresponding operands and requested operations; failure of an independent operation SHALL NOT invalidate unrelated successful results. | F-32; UC-05–07; R209-01 | In a batch of ten independent invocations with one failing, identify the affected invocation and preserve the nine successful results. Do not label an incomplete dependent multi-output result as a complete success. |

### Scope and traceability

SR-CW-023–042 cover UC-05–07/12 and support S1–S3/S6, W3–W5 and applicable R11–19/R28. SR-CW-025 and SR-CW-042 establish non-destructive operation behavior; SR-04 will elaborate working-value availability and retention rather than repeat the same obligations. No implicit priority, overlay, arbitrary attribute aggregation, conflict-resolution engine, persistent recipe, automatic all-pairs comparison or mandatory operation-history entity is introduced. Supported predicate scope is elaborated with discovery and profiling; quantitative mass-processing limits and measurement conditions remain for SR-08. No implementation or accepted OpenSpec specification is changed.

# NAPMS-2 — System Requirements: Communication Set Workbench

**Status:** ACCEPTED TARGET — independent ACCEPT at a9e7cd89, targeted correction verification at 3abfa7b1, and final owner acceptance. Integrated through [PR #211](https://github.com/lehater/napms-2/pull/211) at [f977286d](https://github.com/lehater/napms-2/commit/f977286d07df9372a9cdb8cc564608606dec07a5). SR-01–10 retain this accepted independent-slice baseline; the UC-07/16 comparison refinement in SR-11 (including owner-supported UC-17 outcome consolidation into UC-06) is DRAFT pending integrated adequacy, independent review and owner acceptance. Not a delivery commitment, implementation inventory, architecture or amendment of accepted OpenSpec obligations.

**Source baseline:** [9d2fed64](https://github.com/lehater/napms-2/commit/9d2fed641a1e3620a0cd3a53aea266dfeb6c63a4). Functional, domain and use case foundations are integrated through [PR #207](https://github.com/lehater/napms-2/pull/207), [PR #208](https://github.com/lehater/napms-2/pull/208) and [PR #210](https://github.com/lehater/napms-2/pull/210); [PR #209](https://github.com/lehater/napms-2/pull/209) is research evidence. The [PR #210 independent ACCEPT](https://github.com/lehater/napms-2/pull/210#issuecomment-7739995371) and [targeted correction verification](https://github.com/lehater/napms-2/pull/210#issuecomment-7740685659) establish conceptual sufficiency for this bounded analysis.

## Purpose and scope

Define identifiable, necessary, verifiable target system obligations and verification criteria from the agreed product, functional, domain and behavioral models. Cover independent Communication Set Workbench responsibilities CAP-06.07–06.10, CAP-12.01–12.02, shared F-52–54, applicable F-25 and F-15, and UC-01–15. This is target system design, not an AS-IS assessment, gap analysis, comparison against completed work items, release or implementation planning. No technology, component, interface, data schema or algorithm is selected here.

Preserve mathematical semantics and material contextual distinctions; do not make recognition or authorization of represented traffic a prerequisite for technical processing. The integrated domain-assisted Workbench remains the owner-confirmed central product direction. W10 and R24–R26 require subsequent cross-capability modeling, including applicable CAP-07 and CAP-01/02 knowledge; do not merge capability responsibilities or require complete catalogues. The Product Roadmap now records the integrated direction; SR-11 proposes a bounded common comparison and domain-data matching refinement without changing the 121 existing independent requirement statements or selecting delivery scope.

## Basis and authority

- [Vision](../product/vision.md), [Capability Map](../product/capability-map.md), [Goals](../product/goals.md), [Operational Scenarios](../product/operational-scenarios.md) (especially OS-05, PG-04/10).
- [System Context](system-context.md), [Functional Model](functional-model.md), [Domain Model](../domain.md), [Use Cases](use-cases.md). The current accepted target scope prevails over superseded general target proposals.
- [Interactive Data Workbench Research](research/interactive-data-workbench.md), [Communication Set Algebra research](research/communication-set-algebra.md) (PR #205; non-normative; [original research checkpoint bca80a58](https://github.com/lehater/napms-2/blob/bca80a589712498869b12af439964e818ed8ef83/docs/system/research/communication-set-algebra.md)).
- [Accepted OpenSpec specifications](../../openspec/specs/) remain authoritative for their existing obligations. Identify conflicts with target intent explicitly; do not infer target constraints from experimental implementation, or silently amend existing obligations. No prototype backward compatibility or migration requirement.

## Representation and verification

Follow the [Engineering Profile](../engineering/README.md), applicable contracts and [Documentation Structure](../structure.md). Use lightweight requirements-engineering practice: an obligation expresses what the system must achieve, not how. Each requirement has a stable SR-CW-NNN identifier, a statement (SHALL or SHALL NOT for the proposed target obligation), basis references and verification criteria; add notes only for material constraints or unresolved parameters. Keep identity stable when meaning is unchanged; do not encode capability, release, priority or ordering in the identifier. Reuse shared guarantees and refer to domain invariants without replicating their definitions. Distinguish invalidity, evaluation limitations and operational failure; avoid arbitrary quantitative targets.

A block is DRAFT while being developed, PROPOSED for owner review, and ACCEPTED TARGET after explicit owner acceptance of its content. The integrated document remains PROPOSED pending independent review and final acceptance. Accepted target requirements are design intent, not accepted OpenSpec obligations or commitments to deliver an increment. Subsequent OpenSpec changes, when authorized, may refine and operationalize selected target obligations. Avoid competing canonical statements: link to the applicable normative obligation once established. No OpenSpec change is introduced by this analysis.

Record immediate basis references to applicable F, UC, and named domain invariants or sections; use their existing upstream traceability where unambiguous. Check reverse coverage against CAP, PG, OS, F, UC, domain invariants, S1–S6, W1–W9 and applicable R01–R28 at integrated review. Justify gaps and deferrals, including W10; SR-11 is the subsequent bounded W10 analysis. Verification criteria identify conditions and observable outcomes, not a mandatory test implementation.

## Modeling plan and checkpoint

| Block | Scope | State |
|---|---|---|
| SR-00 | Scope, artifact location, method and baseline | Accepted approach |
| SR-01 | Semantic correctness and data admission | ACCEPTED TARGET |
| SR-02 | Sources, acquisition, retention and normalization | ACCEPTED TARGET |
| SR-03 | Set creation, transformations, relations and batch operations | ACCEPTED TARGET |
| SR-04 | Working values and saved-set lifecycle | ACCEPTED TARGET |
| SR-05 | Discovery, profiling, descriptions and Collection | ACCEPTED TARGET |
| SR-06 | External representation | ACCEPTED TARGET |
| SR-07 | Scoped authority and accountability | ACCEPTED TARGET |
| SR-08 | Quality and operating conditions | ACCEPTED TARGET |
| SR-09 | Integrated adequacy and traceability review | Corrections owner-approved and incorporated |
| SR-10 | Independent review, owner acceptance and integration | ACCEPTED TARGET — integration subject to required checks |

Resolve open decisions at the dependent block: supported semantic and format/type combinations; acquisition initiation; mass-operation guarantees and bounds; naming, availability, retention and deletion; search and profiling scope; representation support; action authority and material audit events; realistic measurement conditions and quality targets. Do not select release support or quantitative thresholds by default. W9 requires later empirical validation.

For each bounded block, analyze sources, propose obligations and verification criteria, resolve material questions with the owner, record accepted content on the working branch and verify the change. Update upstream models only on demonstrated need. Do not map requirements to implementation tasks or assess completed work.

Completion requires sufficient coverage within the declared scope, unambiguous and verifiable obligations, resolved material contradictions, reverse traceability and visible remaining parameters/deferrals, preservation of accepted obligations, independent ACCEPT, owner acceptance and successful applicable checks before squash merge. No claim of implementation verification or empirical performance follows.

## SR-01 — Semantic correctness and data admission

**Status:** ACCEPTED TARGET — owner authorized continuation after discussion of SR-CW-001–008 and deferral of IPv6. This is target requirements design, not an OpenSpec amendment.

The [Domain Model](../domain.md) owns mathematical definitions and admissibility invariants. This block defines shared system guarantees; specific operations, normalization, storage, search, representation and authority are elaborated in subsequent blocks.

| ID | Requirement | Basis | Verification criteria |
|---|---|---|---|
| SR-CW-001 | The system SHALL ensure that the semantic universe and material interpretation of every admitted Communication Set remain unambiguously determinable throughout its availability and use. | Domain Model: typed protocol domains and semantic universe; F-29/31/32; UC-04/12 | Retrieve and reuse a retained set (including an empty set) with its determinate interpretation. If supported constructs change, the existing set retains its original meaning; no implicit change of coverage. |
| SR-CW-002 | The system SHALL admit only semantically admissible combinations of addresses, protocols, parameters and membership-affecting constraints under the applicable interpretation and supported semantic domain. The mandatory semantic support is defined below. | Domain Model: typed protocol domains; F-29/32; UC-04/12 | Reject reversed or out-of-domain port ranges and parameters inapplicable to the selected protocol. For supported port fields distinguish port zero, full-range coverage and unknown values; do not fabricate port coordinates for protocols without them. Unknown membership-affecting constraints are not unrestricted selectors. Exercise IPv4 and applicable TCP/UDP ranges, including both endpoints of the numeric domain, and an unambiguous protocol-only selector without fabricated fields or narrowing to detailed parameter support. |
| SR-CW-003 | The system SHALL admit a directly supplied normalized Communication Set as a complete valid contextualized value or reject the submitted value with a relevant reason, without silently omitting invalid fragments or altering coverage. | F-32; shared direct-input admission for F-31/33; UC-12 | A submitted set containing one invalid fragment is rejected as a whole; correction or explicit resubmission of a different valid subset is permitted. Valid determinate empty coverage and valid coverage with unknown optional provenance are admissible without requiring source registration or named saving. |
| SR-CW-004 | The system SHALL interpret Communication Set coverage extensionally, independently of description order, region count, duplicates and overlaps, preserving joint correlations between the semantic dimensions. | Domain Model: extensional coverage and correlation; F-32; UC-05–07 | Different valid descriptions of equal coverage are mathematically equal. For distinct address pairs a1/a2 and traffic values t1/t2, sets {(a1,t1),(a2,t2)} and {(a1,t2),(a2,t1)} have equal projections but unequal, disjoint coverage. No Cartesian expansion of independent projections is introduced. |
| SR-CW-005 | The system SHALL evaluate requested semantic operations only under an established common interpretation of their operands, using an exact meaning-preserving mapping where differing semantic universes require one. | Domain Model: semantic universe; F-32/52; UC-06/07/13 | When a common interpretation cannot be established, the requested operation produces an explicit non-success outcome rather than a false equality, disjointness or empty result. Contextual comparability is assessed separately; compatible observed and configured sets may be compared mathematically without implying a real-world policy conclusion. |
| SR-CW-006 | The system SHALL provide a successful semantic operation result only when it exactly satisfies the requested operation semantics; inability to establish correctness SHALL be reported explicitly rather than as an approximate, incomplete, silently widened or narrowed success. | F-29/32/33; UC-04–07/11 | Restructuring preserves complete coverage; a requested directed difference contains exactly the base coverage not present in the exclusion coverage. An unrepresentable membership-affecting condition cannot yield a claimed equivalent result. Detailed operation and conversion guarantees are specified in their owning blocks. |
| SR-CW-007 | The system SHALL retain material assertion context and evidence limitations in applicable results, without inferring unsupported observations, configured permissions, authorization or reachability from mathematical coverage. | Domain Model: Source Context and Communication Set Context; F-28–33/52/53; UC-04–14 | Combining observed and configured coverage does not classify the entire result as observed or authorized. Unknown attribution remains unknown; mathematical difference between configured and observed coverage is not proof of safe removability. No mandatory per-region lineage is introduced. Compare mathematically compatible configured sets from different devices or periods; expose material contextual comparability limitations independently of exact mathematical findings, without attributing combined coverage to one device or current time. |
| SR-CW-008 | The system SHALL distinguish valid empty coverage, established absence of data, invalidity, unavailability and inability to complete semantic evaluation in applicable outcomes, subject to permitted disclosure. | F-28–32/52; UC-03/04/12/13; W7 | Exercise each condition independently: no unavailable, invalid, absent or unevaluated value is substituted with valid empty coverage; incomplete evaluation does not establish a negative semantic finding. No protected existence or content is disclosed through diagnostics. |

### Supported semantic scope

- IPv4 is mandatory for the current target Workbench requirements. IPv6 support is deferred, not a mandatory obligation of this slice. Preserve the existing typed address-family concept and family-independent set semantics; no implementation extension mechanism is prescribed.
- Unsupported IPv6 constructs must not be silently discarded or interpreted as IPv4. For a selected normalization type, if unsupported content prevents complete faithful interpretation within the requested semantic scope, the normalization fails under the existing snapshot/type atomicity rule. Raw evidence retention is independent of supported normalization.
- Mandatory semantic support includes IPv4, TCP and UDP with applicable inclusive source and destination port ranges (0–65535), and unambiguous protocol-only selectors. A protocol-only selector denotes its entire applicable protocol domain, not merely the parameter subset currently supported in detail. A source wildcard must preserve its full meaning or fail explicitly; unsupported membership-affecting constraints are not silently ignored. ICMP type/code and other additional conditions remain candidates. Concrete format/type and additional protocol/condition combinations remain open; no exhaustive protocol catalogue or release selection is implied. Owner-confirmed SR09-01.
- The accepted mathematical domain (including inclusive numeric ports 0–65535 and applicability/unknown distinctions) is unchanged. No obligation to implement every concept the model can express follows.

### Block verification and traceability

The eight guarantees cover semantic admission, interpretation, extensional equality, exact operations, assertion context and distinct outcomes. They support S1–S6 and W3–W8 where applicable and form shared constraints for subsequent blocks. They do not replace the detailed obligations for normalization atomicity, set operation families, retention, search completeness, export or authority. No upstream semantic model or accepted OpenSpec specification is changed.

## SR-02 — Sources, acquisition, retention and normalization

**Status:** ACCEPTED TARGET — owner accepted SR-CW-009–022 and mandatory support for ACL and observed network communication data; SR-CW-121 added under owner-confirmed SR09-02. Concrete source format and acquisition method support remains to be determined from practically relevant sources.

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
| SR-CW-017 | The system SHALL establish or accept an indication of source format, validate its applicability and expose supported normalization types for that format. Each mandatory normalization type SHALL have at least one practically usable supported source format. | F-29/30; UC-04; source format and normalized data type | Expose applicable supported type choices for a recognized format. An explicit format indication does not bypass validation; unresolved format or unsupported combinations prevent a claimed successful interpretation. Verify a representative usable input for each mandatory type in an identified supported format; the concrete format selection remains open. |
| SR-CW-018 | The system SHALL interpret all relevant data of the selected type within the raw snapshot faithfully and completely, including necessary referenced definitions; incomplete interpretation SHALL NOT be published as a successful normalized snapshot. | F-29/30; UC-04; snapshot/type atomicity; SR-CW-002/006/008 | If one relevant ACL or required reference cannot be interpreted faithfully, fail that snapshot/type execution with attributable diagnostics identifying the snapshot, type and cause. Distinguish complete nonempty, complete empty, established absence and interpretation failure. Preserve separate object identities; interpretation completeness does not imply exhaustive source coverage. |
| SR-CW-019 | For ACL normalization, the system SHALL derive effective permitted coverage accounting for rule order, permit/deny actions, default action and applicable membership-affecting conditions. | F-29/30; UC-04; Domain Model snapshot invariants; S1/S2 | For a supported ordered ACL containing overlapping permit/deny rules and a default action, the positive normalized set equals its effective permitted coverage. An unrepresentable material condition fails normalization rather than being ignored. An existing ACL with no permits remains an identifiable object with valid empty coverage; absence of ACL data is distinct. |
| SR-CW-020 | The system SHALL support independent normalization of different data types of a raw snapshot and independent repeated normalization executions. | F-29/30; UC-04; S4/S5 | Repeat normalization without reacquiring available original data. Failure of one selected type does not invalidate independently successful types or earlier successful snapshots. Do not require normalization of another type as a universal prerequisite. |
| SR-CW-021 | The system SHALL automatically retain each complete nonempty or complete known-empty normalization result as a new immutable normalized snapshot; normalization SHALL NOT be reported as successfully completed unless retention is established. Established absence and failed interpretation yield no normalized snapshot. | F-28/29; UC-04; Normalized Data Snapshot and Normalization Outcome | Successful repeat interpretation yields a new retained identity even for identical content, preserving raw origin, type, interpretation basis, time and material context. If retention cannot be established, distinguish that outcome from interpretation failure; do not claim a retained identity or invalidate raw evidence or independent successes. Contrast an identifiable ACL with no effective permits (retained empty coverage) with a source containing no ACL data (established absence, no normalized snapshot). |
| SR-CW-022 | Raw and normalized snapshots SHALL have independent retention lifecycles; unavailability of a raw original SHALL NOT invalidate a retained normalized result or change its captured historical context. | F-28; UC-03/04; Domain Model snapshot invariants; S4 | After expiry or deletion of an original, retrieve and reuse its still-retained normalized result with preserved historical provenance and an authorized indication of reduced verifiability. Re-normalization from the unavailable original cannot be claimed successful. |
| SR-CW-121 | For normalization of observed network communications, the system SHALL derive exactly the coverage warranted by the admitted observation facts and their resolved interpretation, preserving joint correlations and material observation context and limitations. | F-29; UC-04; Domain Model Source Context and assertion meaning; S3; SR-CW-002/004/007/018 | Normalize supported observations containing distinct directed address pairs and protocol/parameter combinations; the result contains precisely the supported observed coverage without Cartesian expansion or extrapolation, retaining known observation period, scope and material sampling/aggregation limitations. A missing membership-affecting parameter that prevents faithful interpretation fails the selected snapshot/type execution; it does not become an unrestricted selector. Unknown optional provenance remains unknown. Observed coverage establishes neither configuration nor authorization. |

### Supported data and remaining decisions

- ACL and observed network communications are mandatory normalization data types within this target Workbench scope. Each mandatory type requires at least one practically usable supported source format. IPv4 and the minimum protocol support follow SR-01. Concrete source formats, additional protocol/condition combinations and acquisition methods remain open pending identification of relevant operational sources; no vendor or acquisition protocol is selected by this block. Owner-confirmed SR09-01.
- Routing, interface and other normalized data types are not mandatory Workbench obligations at this stage. Their detailed semantics and support belong to analysis for the relevant consumers (including enforcement applicability). Independence of normalization by data type remains an obligation whenever multiple types are supported. S5 is a conditional cross-type adequacy scenario, not an implicit commitment to routing support in this slice.
- Acquisition initiation and scheduling, exact retention conditions, diagnostic detail beyond attributable outcomes, and eligible metadata edits remain to be resolved in their dependent blocks. No autonomous polling, physical deletion mechanism or retention duration is prescribed.

### Block verification and traceability

SR-CW-009–022 and SR-CW-121 cover UC-01–04 core source lifecycle, acquisition, access and normalization outcomes, and support S1–S5, W1/W6/W7 and R01–04/R23 as applicable. UC-03 descriptive editing is elaborated with shared metadata requirements in SR-05. Retention and working-value lifecycle policy is elaborated in SR-04, authority and accountability in SR-07. No additional domain entity, implementation decision or OpenSpec obligation is introduced.

## SR-03 — Communication Set operations

**Status:** ACCEPTED TARGET — owner accepted SR-CW-023–042, including the four mass-processing patterns and stated scope boundaries.

Scope: CAP-12.02, F-32, UC-05–07/12; Domain Model sections on mathematical coverage and contextualized sets; R11–19/R28 and R209-01. The semantic guarantees in SR-01 and snapshot/object selection in SR-02 apply throughout. Authority and material context remain applicable without requiring recognition or authorization of represented traffic.

### Creation and operand use

| ID | Requirement | Basis | Verification criteria |
|---|---|---|---|
| SR-CW-023 | The system SHALL support direct creation of a valid Communication Set without mandatory source acquisition, source normalization or named saving. | F-32; UC-12; SR-CW-003; S6 | Directly supply complete valid normalized coverage, including determinate empty coverage; obtain an independently usable contextualized value without creating a source snapshot or named entity. Direct input accompanied by unsupported configured, observed or authorized claims does not establish evidence or traffic authorization; preserve the distinction between supplied claims and established facts. |
| SR-CW-024 | The system SHALL support eligible normalized communication objects, saved sets, directly supplied valid sets and available intermediate results as operands for applicable operations. | F-28/31/32; UC-03/05–07/12 | Use each eligible input kind in an applicable operation; independently select multiple objects without implicit union. Selection of non-communication content or a Collection does not itself constitute a valid set operand. |
| SR-CW-025 | Set operations SHALL NOT modify their input values and SHALL make successful result values independently usable without mandatory saving. | F-32; UC-05–07; W4/W5 | Derive a result, reuse it in another operation and retrieve the original unchanged operands. Saving is optional; a subsequent failed operation does not mutate prior values. Availability bounds are addressed in SR-04. |

### Mathematical operations

| ID | Requirement | Basis | Verification criteria |
|---|---|---|---|
| SR-CW-026 | The system SHALL support union of selected compatible Communication Sets, including multiple operands. | F-32; UC-06; R13 | For two or more selected compatible sets, the result contains exactly the coverage present in at least one operand. Union with itself preserves coverage. |
| SR-CW-027 | The system SHALL support intersection of selected compatible Communication Sets, including multiple operands. | F-32; UC-06 | The result contains exactly the coverage common to all selected operands. Disjoint operands produce valid empty coverage. |
| SR-CW-028 | The system SHALL support directed difference with an explicit base set and one or more explicitly selected exclusion sets. | F-32; UC-06; R15 | The result contains exactly the base coverage outside the union of exclusions. Difference of a set with itself is empty; changing base/exclusion roles yields the corresponding directed result. |
| SR-CW-029 | The system SHALL support symmetric difference of two compatible Communication Sets. | F-32; UC-06/07 | The result contains exactly the coverage belonging to one but not both operands. Do not infer a multi-operand difference meaning from an ambiguous request. |
| SR-CW-030 | The system SHALL support derivation of an exact semantic subset of a set satisfying an explicitly defined supported selection criterion. | F-32; UC-06; R12 | Derive exactly the matching coverage, including partial regions when a criterion clips coverage. No match produces valid empty coverage. Selecting entire matching objects is distinct from deriving a semantic subset. For a field predicate P interpreted over the compatible semantic universe, the result is A intersect P, including the empty result if disjoint. The same predicate meaning applies in SR-CW-061/065. |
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
| SR-CW-035 | The system SHALL determine mathematical equality, directed inclusion, overlap and disjointness of compatible sets. | F-32; UC-07; R17 | Correctly distinguish equal coverage with differing descriptions, strict inclusion in each direction, partial overlap and disjointness. Inability to evaluate is not a negative finding. For compatible universes, two empty sets are equal and disjoint; empty is included in every set, and a nonempty set is not included in empty. Identical nonempty sets are equal and overlap. Distinguish strict from non-strict inclusion and direction; incompatible empty universes without an exact common interpretation are not evaluable. |
| SR-CW-036 | The system SHALL provide requested common and differing coverage of compared sets as independently usable Communication Sets. | F-32; UC-07; R14/R17 | For A and B provide requested intersection, A minus B and B minus A; the three parts are pairwise disjoint and their union equals A union B. Empty parts are valid. |
| SR-CW-037 | The system SHALL evaluate explicitly specified supported coverage expectations as satisfied, not satisfied or not evaluable, and provide requested violating coverage where determinable. | F-32; UC-07; R28 | Check inclusion of a required reference set and disjointness from an excluded reference set; when violated, provide the respective missing or overlapping coverage on request. Indeterminate semantics or unavailable required data produce a not-evaluable outcome with reason. Apply SR-CW-035 empty-set boundary cases to required and excluded coverage expectations. |

Mathematical findings remain distinct from contextual comparability and conclusions about authorization, policy conformity or reachability (SR-CW-005/007).

### Mass-processing patterns

| ID | Requirement | Basis | Verification criteria |
|---|---|---|---|
| SR-CW-038 | The system SHALL support an aggregate result from multiple explicitly selected operands; success requires every operand specified for that result. | F-32; UC-06; R209-01 many-to-one | Request union of several sets with one required operand unavailable; no complete aggregate success is reported. An explicitly changed input selection may define a new operation. |
| SR-CW-039 | The system SHALL support comparison of a reference set with multiple selected sets, providing independently attributable comparison outcomes. | F-32; UC-07; R209-01 one-to-many | Compare one reference with three candidates; return separate findings and requested fragments per evaluable pair; failure of one comparison does not invalidate the other two. |
| SR-CW-040 | The system SHALL support application of the same specified supported operation to multiple independent input sets. | F-32; UC-05/06; R209-01 independent batch | Restructure or derive coverage from each selected set independently; do not implicitly union them or impose cross-input atomicity. |
| SR-CW-041 | For operations producing multiple outputs under SR-CW-031/036, the system SHALL support independent use of each specified output under the working-value guarantees. | F-32; UC-06/07; R209-01 one-to-multiple-results; SR-CW-031/036/043 | Produce both parts of a complete split or requested comparison fragments; each result can be selected and reused separately. |
| SR-CW-042 | Mass-processing outcomes SHALL be attributable to their corresponding operands and requested operations; failure of an independent operation SHALL NOT invalidate unrelated successful results. | F-32; UC-05–07; R209-01 | In a batch of ten independent invocations with one failing, identify the affected invocation and preserve the nine successful results. Do not label an incomplete dependent multi-output result as a complete success. |

### Scope and traceability

SR-CW-023–042 cover UC-05–07/12 and support S1–S3/S6, W3–W5 and applicable R11–19/R28. SR-CW-025 and SR-CW-042 establish non-destructive operation behavior; SR-04 will elaborate working-value availability and retention rather than repeat the same obligations. No implicit priority, overlay, arbitrary attribute aggregation, conflict-resolution engine, persistent recipe, automatic all-pairs comparison or mandatory operation-history entity is introduced. Supported predicate scope is elaborated with discovery and profiling; quantitative mass-processing limits and measurement conditions remain for SR-08. No implementation or accepted OpenSpec specification is changed.

## SR-04 — Working values and saved-set lifecycle

**Status:** ACCEPTED TARGET — owner accepted SR-CW-043–057 and the retention policy below.

Scope: CAP-12.01, F-28/31/32, UC-08–10, shared working-value guarantees, Named Communication Set, R20/R21/R23 and W4–W6. Source snapshot retention (SR-02) and non-destructive operations (SR-03) remain applicable. Working-only values, retained source snapshots and explicitly saved named sets have distinct availability guarantees; saving is not a mandatory prerequisite for using a valid value.

### Working-value availability and interruption

| ID | Requirement | Basis | Verification criteria |
|---|---|---|---|
| SR-CW-043 | The system SHALL support simultaneous independent availability of multiple working values during ongoing work. | F-31/32; UC-05–10; W4/W5; SR-CW-025 | Select and reuse distinct earlier operands, intermediate results and alternatives; producing another result or saving one does not silently consume the others. Availability remains subject to disclosed operating conditions. |
| SR-CW-044 | The system SHALL make the retention status of a value and material conditions of its further availability apparent. | F-31/32; UC-08–10 shared guarantees; R21 | Distinguish working-only values, retained source snapshots and successfully saved named sets before reliance on future availability. Mere inspection, transformation or selection does not imply retention. |
| SR-CW-045 | Before a supported user-initiated action that would discard available unsaved values, the system SHALL disclose the material loss consequences and allow selective saving, cancellation or knowing discard. | UC-08–10 shared guarantees; R21 | With several available unsaved values, request an action that would discard them; allow saving selected values, cancelling or knowingly discarding. Failed saving does not count as retention. Actions without such loss need not trigger a warning. |
| SR-CW-046 | Following an interruption, the system SHALL support retrieval of successfully saved values and other still-available retained materials under applicable authority and lifecycle conditions. Recovery of unsaved working values is not mandatory. | UC-08/09 shared interruption guarantees; R21; W6 | After ordinary or unexpected interruption, resume new work using retained named values and evidence. Do not promise recovery of the previous working state or silently substitute stale, reconstructed or empty values for lost ones. |

### Explicit saving

| ID | Requirement | Basis | Verification criteria |
|---|---|---|---|
| SR-CW-047 | The system SHALL support explicit saving of any selected eligible valid contextualized Communication Set as an independent named entity. | F-31; UC-08; R20 | Save a selected source-normalized value, directly supplied valid value, prior saved value or available working result, including a valid determinate empty set. Do not implicitly save or union other selected or available values. |
| SR-CW-048 | A saved set SHALL have stable identity, a human-readable name, creation time, immutable coverage, determinate semantic interpretation and material captured provenance/context. | Named Communication Set; F-31; UC-08; SR-CW-001/007 | Retrieve a saved value and verify its identity, name, creation time, coverage, interpretation and available material context. Optional user description remains separate from captured evidence. |
| SR-CW-049 | Saving a set SHALL NOT replace existing saved sets, modify its input or cause loss of other otherwise available working values. | F-31/32; UC-08 | Save equal coverage again, including under an equal name, and obtain a distinct identity. A failed save does not alter the selected value or discard otherwise available working values. |
| SR-CW-050 | A saved set SHALL retain its semantic completeness and usability independently of the subsequent availability of originating snapshots. | F-31; UC-08/09; W6 | Delete or expire the original raw and normalized snapshots; the still-retained named set remains usable with unchanged coverage and captured context, and material evidence-availability limitations are apparent within permitted disclosure. |
| SR-CW-051 | The system SHALL report successful saving only when independent availability of the saved entity has been established. | F-31; UC-08 | Successful save establishes an independently retrievable entity; failed or uncertain retention does not yield a fictitious success or incomplete saved entity. |
| SR-CW-052 | If the outcome of an attempted save is uncertain, the system SHALL allow determination of whether the corresponding retained entity exists before reliance on the outcome or retrying. | UC-08 shared interruption guarantees; R21 | Simulate loss of confirmation after an attempted save; the actor can establish whether that attempt produced a retained entity, distinguishing it from other entities with equal names or coverage. No specific idempotency or recovery mechanism is prescribed. |

### Access and management

| ID | Requirement | Basis | Verification criteria |
|---|---|---|---|
| SR-CW-053 | The system SHALL support identification, retrieval and reuse of available authorized saved sets. Independent retrieval of multiple selected identities SHALL provide separately attributable outcomes within permitted visibility. | F-31; UC-09; R20/R23 | Identify and retrieve exact saved identities directly or through applicable criteria, including when names are equal. Obtain the immutable value and material context without reacquisition or transformation. Missing or inaccessible values are not substituted. Select multiple exact identities with one unavailable or inaccessible; retain independently available authorized values without substitution, implicit combination or protected existence disclosure. A subsequent dependent operation requiring all operands remains subject to SR-CW-042. |
| SR-CW-054 | The system SHALL support modification of a saved set's name and optional description subject to the immutability guarantee SR-CW-074, including preservation of its creation time. | F-31; UC-10; R08; SR-CW-074 | Rename and describe a selected authorized saved entity; identity-based references and captured value remain unchanged. Reject invalid or unauthorized edits without changing existing metadata. Changing coverage or captured context requires a new derived or directly specified value and explicit save. |
| SR-CW-055 | The system SHALL support explicit deletion of a saved set after disclosing material consequences within the actor's permitted visibility. | F-31; UC-10 | Identify the exact entity, disclose material loss and known affected references where authorized, and establish deletion under applicable authority and retention constraints before reporting success. Retrieval of the deleted entity no longer succeeds. |
| SR-CW-056 | Deletion of a saved set SHALL NOT cascade-delete originating snapshots, other saved sets, independently available derived values or collections. | F-31/54; UC-10/15; Named Communication Set | Delete a member set; other retained or independently available values and the collection remain unaffected. Unavailable membership is not silently substituted. A working reference dependent on the deleted entity need not keep its payload available. |
| SR-CW-057 | The system SHALL support independent saving, descriptive editing and deletion of multiple explicitly selected sets, with separately attributable outcomes. | F-31; UC-08–10; R209-01 | Apply each lifecycle action to multiple eligible values/entities with the respective requested metadata where applicable. Failure of one independent action does not invalidate unrelated successes. |

### Retention policy and scope

- Names need not be unique; stable identity, not name or mathematical equality, distinguishes entities. A collision never silently overwrites another saved entity.
- Raw and normalized snapshots have independent applicable retention policies (SR-CW-022). Exact periods and capacity conditions remain for SR-08; no arbitrary duration is set.
- Named sets are retained by default until explicit deletion, subject to mandatory applicable retention restrictions. Retention and disclosure remain subject to authority.
- Automatic saving of working values, recovery of unsaved state, trash/restore, managed version chains and mandatory transformation history are not required. No managed session, physical copying or physical deletion mechanism is prescribed.

### Block verification and traceability

SR-CW-043–057 cover UC-08–10 and shared working-value guarantees, including independent availability, foreseeable loss, confirmed or uncertain saving, retained retrieval, descriptive edits and deletion. They support W4–W6 and R08/R20/R21/R23. Shared source metadata and collection references are elaborated in SR-05, authority/accountability in SR-07, operating bounds in SR-08. No accepted OpenSpec specification or upstream model is changed.

## SR-05 — Discovery, profiling, metadata and collections

**Status:** ACCEPTED TARGET — owner accepted SR-CW-058–082, the minimum search and profiling scope, and the collection lifecycle decisions below.

Scope: F-52–54, UC-03/13–15, R05–10/R18/R23, W1–W3/W6/W9 and the Domain Model's descriptive metadata and Collection semantics. Discovery identifies relevant materials; profiling characterizes them; descriptive metadata makes them recognizable; collections retain references. These functions do not modify mathematical coverage or source evidence. SR-01–04 and applicable authority/accountability constraints apply throughout.

### Discovery

| ID | Requirement | Basis | Verification criteria |
|---|---|---|---|
| SR-CW-058 | The system SHALL support discovery within an explicitly specified scope, including the entire eligible authorized retained corpus. | F-52; UC-13; R05/W1 | Search all eligible authorized retained materials, explicitly selected materials and the members of a selected collection. No implicit expansion to related materials outside the chosen scope. |
| SR-CW-059 | The system SHALL support discovery by available descriptive metadata and material provenance characteristics. | F-52; UC-03/13; R05/R08 | Find eligible retained materials using the applicable name, description, source, data type, acquisition time or known observation period. Unknown provenance is not fabricated to satisfy a criterion. |
| SR-CW-060 | The system SHALL support discovery by original content of raw data without requiring normalization. | F-52; UC-13; R05 | Find an explicitly requested text fragment in eligible available textual raw content, including content of unknown native format. A native text match is not a normalized coverage match. |
| SR-CW-061 | The system SHALL support discovery by normalized semantic fields and their combinations, using nonempty intersection with the joint coverage predicate to identify matching objects. | F-52/32; UC-13; SR-CW-004 | Find matching objects by selected source/destination address ranges, protocols and applicable parameters. For an ACL covering TCP destination ports 80–90, a criterion for port 85 or range 85–95 matches the ACL; 91–95 does not. Do not match disjoint or merely separately matching marginal projections. Valid empty sets do not match a nonempty-intersection predicate; unevaluated candidates are not negative matches. |
| SR-CW-062 | The system SHALL support use of a reference Communication Set as a search criterion through mathematical equality, directed inclusion and overlap. | F-52/32; UC-13; R05/R18; SR-CW-035 | Search with a reference set for equal, containing, contained or overlapping eligible sets as explicitly requested. Return the correct objects irrespective of representation; incompatible semantics are not negative matches. Apply the empty-set and directional relation boundary cases of SR-CW-035 to reference-set search. |
| SR-CW-063 | Discovery results SHALL provide sufficient information to identify matching objects, understand the basis of the match and recognize material search limitations. | F-52; UC-13; R05 | Inspect independently identified matches, relevant context and matching evidence or semantic coverage within permitted disclosure. Same-name objects in different snapshots remain distinguishable. |
| SR-CW-064 | The system SHALL distinguish absence of matches from inability to evaluate the full specified search scope. | F-52; UC-13; SR-CW-008 | Where an eligible candidate cannot be evaluated because of unavailable content, unsupported normalization or incompatible semantics, do not report an unqualified complete negative result. Expose material limitations without disclosing protected content, identities or counts. |
| SR-CW-065 | The system SHALL support refinement of discovery criteria, independent selection of matching objects and derivation of matching semantic subsets through applicable set operations. | F-52/32; UC-13/06; SR-CW-030; SR-CW-061 | Refine a search, select multiple matches independently, and explicitly derive matching coverage from an eligible set. Selection of entire objects neither changes nor implicitly combines their coverage. A requested matching fragment uses exactly the intersection of the selected object's coverage with the same predicate; e.g. ports 85–90 for ACL coverage 80–90 and criterion 85–95. |

Mandatory search scope: available names and descriptions; source, data type, acquisition time and known observation period; literal text fragments in accessible textual source data; normalized source/destination addresses and ranges, protocols and applicable parameters; equality, directed inclusion and overlap; entire eligible authorized corpus, selected materials and collection members. Supported combinations of semantic fields follow the admitted communication semantics. No mandatory regular expressions, specialized query language, persistent search history or saved query definitions; no automatic normalization as a search prerequisite.

### Profiling and task fitness

| ID | Requirement | Basis | Verification criteria |
|---|---|---|---|
| SR-CW-066 | The system SHALL support independent examination of accessible material characteristics without requiring discovery, transformation or persistence of the profile. | F-53; UC-14; R06/W2 | Profile a selected available raw artifact, normalized object, named set or valid working value as applicable without altering it or creating a managed profile entity. |
| SR-CW-067 | The system SHALL provide applicable characteristics of data representation. | F-53; UC-14; R06 | For a Communication Set provide the number of represented regions. Two descriptions of equal coverage may have different region counts; no inference of traffic frequency or elementary set cardinality follows. |
| SR-CW-068 | The system SHALL provide characteristics of semantic coverage, including individual dimensions and material relationships between dimensions. | F-53/32; UC-14; SR-CW-004 | Examine source and destination address coverage, protocol composition, applicable parameter coverage and directed source/destination relationships. Equivalent sets yield equivalent exact semantic characteristics; marginal summaries do not establish joint coverage. |
| SR-CW-069 | The system SHALL provide known provenance, time, scope/applicability context and interpretation limitations of selected materials. | F-53; UC-14; R07/R23; SR-CW-007 | Inspect material source/assertion meaning, scope, acquisition or observation time and known evidence gaps. Unknown information remains unknown; native inspection is not evidence of normalized coverage. |
| SR-CW-070 | Provided characteristics SHALL identify what is measured, applicable units, evaluation scope and material precision or completeness limitations. | F-53; UC-14 | Distinguish exact coverage from partial or sampled evaluation, representation counts from semantic quantities, and valid empty results from unavailable or inapplicable measures. No unsupported statistic is fabricated. |
| SR-CW-071 | The system SHALL support assessment of fitness for an explicitly stated task through available characteristics, limitations and applicable mathematical checks. | F-53/32; UC-14/07; R07/R23; W3/W6 | Given an explicit coverage expectation or time/context need, provide relevant available facts, gaps and applicable exact checks. A valid set need not be fit for the task; no universal quality score, unsupported policy-conformity or reachability conclusion is inferred. |
| SR-CW-072 | The system SHALL support refinement of examination scope and subsequent selection of objects or derivation of semantic subsets of interest. | F-53/32; UC-14/06 | Narrow the examined scope, inspect the relevant material, select an eligible object or explicitly derive a subset without changing the original. |

Minimum Communication Set profiling characteristics: representation region count; source and destination address coverage; protocol composition; coverage of applicable protocol parameters; directed source/destination relationships; known provenance, assertion context and time; interpretation/evidence limitations. Characteristics apply where defined for the selected material type. No mandatory enumeration of elementary communications, universal statistical model or independently retained Profile entity.

### Descriptive metadata

| ID | Requirement | Basis | Verification criteria |
|---|---|---|---|
| SR-CW-073 | The system SHALL support assignment and modification of user-maintained names and descriptions of eligible retained materials. | F-28/31/54; UC-03/10/15; R08 | Assign or edit a name and optional description of an eligible raw snapshot, normalized snapshot, snapshot-qualified normalized object, named set or collection under applicable authority. Reusable source descriptions are governed by SR-CW-009. |
| SR-CW-074 | Descriptive metadata changes SHALL NOT modify a material's identity, content, mathematical coverage or captured provenance. | Domain Model descriptive metadata; UC-03/10/15; SR-CW-054 | Rename or describe an ACL object; snapshot-qualified identity, original content, coverage and captured context remain unchanged. Reject invalid or unauthorized edits without changing existing metadata. |
| SR-CW-075 | Current user-maintained descriptive metadata SHALL be available during subsequent authorized retrieval and discovery of the corresponding materials. | F-28/31/52/54; UC-03/09/13/15; R08 | Retrieve and find an edited material using its updated description, subject to visibility. A descriptive name does not replace captured source-native identity or establish authorization. |

Eligible targets are raw and normalized snapshots, independently identifiable objects within normalized snapshots, named sets and collections. No arbitrary annotation engine, tags or extensible user-defined region attributes are required.

### Collections

| ID | Requirement | Basis | Verification criteria |
|---|---|---|---|
| SR-CW-076 | The system SHALL support creation, identification, retrieval, descriptive modification and deletion of named collections. | F-54; UC-15; Collection | Create and retrieve an empty or populated collection with stable identity, name and optional description; rename it without changing membership or identity; explicitly delete it. |
| SR-CW-077 | The system SHALL support adding and removing references to eligible retained materials in a collection. | F-54; UC-15; Collection membership | Add and remove references to raw snapshots, normalized snapshots, eligible snapshot-qualified objects and named sets. A transient working value requires eligible retention before referencing for later reuse. |
| SR-CW-078 | The system SHALL allow a material to be referenced by multiple collections without changing its identity or content. | F-54; UC-15 | Reference the same object from two independent collections; both reference the same identity, not copies of its content. |
| SR-CW-079 | The system SHALL support use of available eligible collection members for independent operand selection and determination of search scope. | F-54/52/32; UC-15/13 | Retrieve a collection, independently select eligible available operands and search within its stated member scope. A collection itself is not a Communication Set. |
| SR-CW-080 | Collection membership SHALL NOT imply copying, semantic combination, lifetime extension or additional authority over referenced materials. | F-54; UC-15; Domain Model reference semantics | Add members with different contexts and independent lifetimes; no union, mutation, retention extension or access grant follows. Access to the collection does not grant member access. |
| SR-CW-081 | Deletion of a collection or removal of a reference SHALL NOT delete referenced materials. | F-54; UC-15; SR-CW-056 | Remove a reference and delete its collection; member entities and their other collection memberships remain independently available subject to their own conditions. |
| SR-CW-082 | The system SHALL expose material unavailability of collection members within permitted visibility without silently substituting materials or implying complete resolution. | F-54; UC-15; Collection availability | Delete, expire or lose access to a referenced member; preserve independent collection and other members. Expose applicable availability limitations without protected disclosure or substituting another object. |

### Collection policy and scope

- Empty collections are valid; unique collection names and nested collections are not required. Collections are retained until explicit deletion by default, subject to applicable mandatory retention restrictions.
- Retain unavailable member references until explicitly removed, unless security or mandatory retention constraints require otherwise. Automatic cleanup of unavailable references is not required. Disclosure of references and availability remains subject to authority.
- Saved queries (R10) and procedure replay (R22) are deferred. Collection membership implies neither a stored query or procedure nor retention of the previous working state.

### Block verification and traceability

SR-CW-058–082 cover UC-13–15 and UC-03 descriptive editing, with retrieval, algebra and saved-set requirements reused from SR-01–04. Search and profile correctness preserve joint communication semantics and distinguish evaluation limitations from negative findings. W9 remains subject to later empirical validation under realistic operating conditions. Detailed authority and disclosure requirements follow in SR-07, performance and operating bounds in SR-08. No domain-based enrichment, new managed entity beyond the accepted Collection, implementation design or OpenSpec change is introduced.

## SR-06 — External representation

**Status:** ACCEPTED TARGET — owner accepted SR-CW-083–092 and two mandatory classes of external representation.

Scope: CAP-06.10, F-33, UC-11, R27, W8; Representation Format, External Representation and Conversion Outcome in the Domain Model. SR-01 semantic guarantees and applicable authority/accountability constraints apply throughout. Conversion is not source-native round-trip reconstruction, policy reconciliation, deployment preparation or device change execution.

| ID | Requirement | Basis | Verification criteria |
|---|---|---|---|
| SR-CW-083 | The system SHALL support conversion of eligible valid normalized data to supported external representation formats. Each mandatory external representation class SHALL have at least one supported format. | F-33; UC-11; CAP-06.10 | Obtain a usable external representation of selected normalized communication coverage in a supported format under its defined interpretation. Other supported data types use their respective equivalence semantics. Verify a usable equivalent output for each mandatory class using representative selected coverage; concrete format and representability boundaries remain open. During subsequent format selection, demonstrate jointly sufficient supported paths for S1/S2 with actual ACL semantics, S3 with observed-data semantics and S6 with direct normalized input, including usable equivalent external representation where required. This is a prerequisite to concrete scenario acceptance, not universal representability or round-trip support. |
| SR-CW-084 | The system SHALL expose applicable supported representation formats and the interpretation parameters necessary for their use. | F-33; UC-11 | For a selected normalized subject, identify supported format/type combinations and required parameters; unresolved material parameters prevent a claimed successful conversion. |
| SR-CW-085 | The system SHALL support export of eligible normalized objects, directly supplied valid sets, saved sets and available intermediate results without mandatory prior named saving. | F-28/31/32/33; UC-11/12; S6 | Convert each eligible input kind directly; no mandatory source acquisition, restructuring or named retention follows. Select the exact subject; derivation of a subset is an explicit separate operation. |
| SR-CW-086 | An external representation of a Communication Set SHALL express the complete selected coverage under the applicable target-format interpretation. | F-33; UC-11; Domain Model external representation; SR-CW-004/006 | Interpret the output under the selected target semantics and establish equality with the input coverage, preserving direction, joint correlations and membership-affecting constraints. Account for ordering, actions, defaults and wildcard conventions where applicable. A valid empty set requires determinate empty coverage, not merely absent output. |
| SR-CW-087 | If semantic equivalence cannot be established, the system SHALL explicitly report conversion failure without delivering a usable non-equivalent partial representation as successful export. | F-33; UC-11; SR-CW-006 | Select a target unable to express a material membership condition; report inability with relevant diagnostics. Do not silently omit, broaden or narrow coverage. A different supported format or explicitly derived different subject may be requested separately. |
| SR-CW-088 | The system SHALL make material interpretation, provenance/assertion context and evidence limitations available with the export result, even if the native target format cannot encode those descriptive facts. | F-33; UC-11; SR-CW-007 | Export a mixed-source union or observed coverage. Relevant context and limitations remain available without claiming configuration on a particular device, authorization or actual reachability. Distinguish inability to encode descriptive context natively from inability to represent membership semantics. |
| SR-CW-089 | The system SHALL support independent export of multiple selected subjects with separately attributable conversion outcomes. | F-33; UC-11; R209-01 | Convert several selected subjects; one unsupported or failed conversion does not invalidate independently successful outputs. Do not implicitly union selected sets. |
| SR-CW-090 | When exporting multiple subjects in a single representation, the system SHALL preserve all required selected content without implicit combination or omission. | UC-11 aggregate extension; F-33; SR-CW-038 | Request one representation containing several distinct selected objects. Preserve each object's intended semantics and boundaries; if any required content cannot be faithfully represented, do not report complete aggregate success. |
| SR-CW-091 | The non-destructive operation guarantee SR-CW-025 SHALL also apply to external representation, including input values, source snapshots and named sets. | F-33; UC-11; SR-CW-025 | After successful or failed conversion, original coverage, captured context and retained identities remain unchanged. |
| SR-CW-092 | The system SHALL distinguish successful conversion, unsupported format, semantic unrepresentability and failure to make the result available. | UC-11; Conversion Outcome; SR-CW-008 | Exercise unsupported format/type, unrepresentable coverage, and a failure to provide a produced result. Distinguish those outcomes from successful export, invalid or unavailable input and valid empty coverage, within permitted disclosure. Do not claim successful completion when delivery has failed. |

### Supported representation scope

Two classes of external representation are mandatory for this target Workbench:

- General structured representation for independent external processing of normalized Communication Sets.
- ACL representation in supported access-list syntax, preserving effective permitted coverage.

At least one practically usable supported format is required for each mandatory class (SR-CW-083). Specific formats, supported source/target combinations and interpretation parameters remain open pending identification of practically relevant sources and consumers, in conjunction with SR-02. This does not require every format to represent every supported set. CSV, JSON and Cisco ACL syntax are candidates, not selected requirements. Empty values, ranges, protocol applicability and unconstrained selectors must have defined interpretation in any chosen format. No requirement to import every export format, reconstruct original native syntax, maintain export history, introduce a managed Export entity or perform deployment follows.

Existing accepted policy-export obligations and F-42 remain separate and unchanged. General representation must not bypass scoped authority, coherent evaluation, provenance or incomplete materialization requirements applicable to authorized-policy export. Conversion of normalized coverage alone does not establish traffic authorization.

### Block verification and traceability

SR-CW-083–092 cover UC-11, support S1/S2/S3/S6, W8, R27 and OS-05, and reuse exact semantic and non-destructive operation guarantees. Specific context delivery, format contracts and operational limits remain subsequent requirements/design decisions. No upstream model, implementation or accepted OpenSpec specification is changed.

## SR-07 — Scoped authority and accountability

**Status:** ACCEPTED TARGET — owner accepted SR-CW-093–105 and the minimum mandatory accountability event scope below.

Scope: CAP-11 System Activity Audit, CAP-13 User Authority Management, F-15 and F-24–26, applicable UC-01–15. These are cross-cutting obligations of the independent Workbench, not complete models of CAP-11 or CAP-13. Action authority concerns what an actor may do with system data; traffic authorization concerns represented network communications. Neither mathematical processing nor authorization to use the Workbench establishes traffic authorization. Earlier capability references in the Functional Model are interpreted against the accepted current Capability Map.

### Scoped authority

| ID | Requirement | Basis | Verification criteria |
|---|---|---|---|
| SR-CW-093 | The system SHALL establish the identity of the actor performing a protected action using trusted identity evidence rather than arbitrary caller assertions. | F-26; CAP-13; UC-01–15 | Attempt to assert another actor's identity without trusted evidence; the protected action is not attributed to or authorized as that actor. |
| SR-CW-094 | The system SHALL determine admissibility of a protected action using the actor's effective authority at the applicable evaluation time, the requested action and its relevant data scope. | F-24/25; CAP-13; UC-01–15 | Evaluate a protected action within and outside the applicable granted scope; expired or revoked grants do not establish current authority. Authority to process a set containing unauthorized network communications does not itself authorize the traffic. Request a dependent union, comparison, save or export requiring an operand outside the actor's processing authority; reject the unauthorized processing and disclosure without silently omitting the operand. Independent authorized outcomes remain unaffected. |
| SR-CW-095 | Authority for distinct action kinds SHALL be independently determinable; permission to read data SHALL NOT automatically confer permission to modify, delete or export it. | F-25; CAP-13; UC-03/08–11/15 | A read-authorized actor without edit, delete or export authority can retrieve eligible data but cannot perform those other protected actions. |
| SR-CW-096 | The system SHALL reject protected actions for which necessary authority is absent. | F-25; UC-01–15 | Attempt an action without the requisite authority; no unauthorized disclosure or state change occurs. Rejection does not invalidate unrelated authorized results. |
| SR-CW-097 | The system SHALL enforce applicable visibility constraints when providing content, metadata, discovery and profiling results, diagnostics and collection information. | F-25/52–54; UC-03/09/13–15; SR-CW-064/082 | Search, profile or inspect a collection spanning restricted material; responses, summaries, counts, diagnostic details and reference visibility do not disclose protected information. Authorized results and permissible evaluation limitations remain distinguishable. A derived result, aggregate, saved value or export must not be used to disclose protected input or findings without applicable authority. |
| SR-CW-098 | Access to a collection, saved set or derived result SHALL NOT automatically confer access to related original materials. | F-25/28/31/54; UC-09/15; SR-CW-080 | Access an authorized saved value or collection referencing a restricted original; the actor does not thereby obtain permission to retrieve the original or its protected metadata. Test access to an independently authorized derived value with a restricted original: permitted value access remains distinct from original retrieval. No automatic permanent inheritance of all source grants is required. |
| SR-CW-099 | The system SHALL enforce equivalent action-authority rules independently of the interaction channel. | F-25/26; External Domain Client ES-06; System Context | Submit equivalent protected requests with the same trusted actor, effective grants, action and scope through supported channels; the authority outcome is equivalent. No channel bypasses domain admission or visibility constraints. |

Protected action groups include source lifecycle; acquisition and submission; retrieval, discovery and inspection; normalization, set creation, transformation, comparison and profiling; saving; descriptive editing and deletion; collection lifecycle and membership; export; audit retrieval; and authority assignment, modification and revocation. This is a scope of application, not a permission taxonomy or role model. Detailed grants, administration and subject/scope rules belong to CAP-13. Workbench actors need applicable action authority, not prior traffic authorization.

### Accountability

| ID | Requirement | Basis | Verification criteria |
|---|---|---|---|
| SR-CW-100 | The system SHALL record attributable evidence of material actor actions and their outcomes. | CAP-11; F-15; UC-01–15 | Perform a material action from the mandatory event scope below, including a rejected protected action; obtain an attributable record of the action and established outcome rather than fabricated success. |
| SR-CW-101 | A record of a material action SHALL identify the actor, time, action kind, affected object or data scope, outcome and applicable authority basis. | F-15/25/26; CAP-11 | Inspect a permitted record of acquisition, normalization, deletion or export; determine the actor, time, affected subject, outcome and authority basis. Preserve historical identity when an object is no longer available. Where identity cannot be resolved, record that limitation rather than inventing an actor. |
| SR-CW-102 | Subsequent changes to authority, descriptions or object availability SHALL NOT rewrite historical facts about earlier actions. | F-15/24/25; CAP-11; Domain Model context invariants | After changing or revoking a grant, renaming or deleting an affected object, retrieve its still-retained accountability record with the original historical facts and authority basis intact. |
| SR-CW-103 | The system SHALL support authorized retrieval and filtering of material action records. | CAP-11; F-15 | Retrieve permitted records by applicable actor, time, action kind, subject/scope or outcome; enforce visibility of the records and their referenced details. |
| SR-CW-104 | The system SHALL protect accountability evidence against unauthorized alteration, deletion and disclosure. | CAP-11/13; F-15/25 | Unauthorized attempts to alter, delete or disclose audit evidence are rejected. Applicable authorized retention actions do not rewrite historical facts of surviving records. |
| SR-CW-105 | Accountability records SHALL NOT substitute for domain data, source provenance or the history of network communication authorization. | F-15; Domain Model; SR-CW-007 | An audit record of export or transformation does not establish traffic authorization, reconstruct the complete source evidence or replace the captured context of a saved set. |

### Mandatory event scope

Record material actions and established outcomes for source creation, modification and removal; acquisition; normalization; named-set saving and deletion; descriptive metadata changes; collection creation, modification (including membership) and deletion; export; authority assignment, modification and revocation; and rejection for insufficient authority. Authority administration events are a shared CAP-13/CAP-11 obligation rather than a new Workbench-specific administration subsystem.

Ordinary inspection, discovery requests and intermediate mathematical operations are recorded according to applicable audit policy; a complete work-history catalogue, retention of all intermediate values and logging full query or exported payloads are not mandatory. Record sufficient facts for accountable investigation while avoiding unnecessary disclosure of protected data. Exact event retention and operating failure conditions are to be resolved with SR-08 and the relevant shared-capability modeling. No specific authentication technology, RBAC/ABAC choice, log format, storage mechanism or external IAM/SIEM integration is selected.

### Block verification and traceability

SR-CW-093–105 constrain UC-01–15 and SR-01–06 through applicable action admission, visibility and accountability. They preserve independent authority and traffic-authorization semantics, including the accepted policy-export obligations. Detailed CAP-11 and CAP-13 modeling remains separate; no upstream model, implementation or accepted OpenSpec specification is changed.

## SR-08 — Quality requirements and operating conditions

**Status:** ACCEPTED TARGET — owner accepted SR-CW-106–120 and the approach to determining the operating profile without arbitrary numeric targets. Acceptance concerns the qualitative obligations and the identified open parameters, not unspecified quantitative acceptance thresholds.

Scope: cross-cutting quality and operating conditions for the independent Workbench. Existing semantic correctness, integrity, independent failure boundaries, recovery, confidentiality, accountability and interoperability guarantees in SR-01–07 remain applicable; this block elaborates operating conditions and behavior at their limits.

### Performance and resource boundaries

| ID | Requirement | Basis | Verification criteria |
|---|---|---|---|
| SR-CW-106 | The system SHALL perform supported operations within the established operating characteristics and supported data volumes. | PG-04/10; OS-05; W9; UC-02–15 | Measure representative operations against the subsequently agreed operating profile, workload and environment. Quantitative acceptance remains pending until values and measurement conditions are established. |
| SR-CW-107 | Material bounds on supported data volume, operand count, result count and working-value availability duration SHALL be explicitly defined. | UC-05–10; R209-01; W9 | Inspect the applicable operating profile and exercise representative boundary cases. Distinguish supported operation conditions from unsupported or exceeded bounds; do not imply unbounded capacity. |
| SR-CW-108 | The exactness and explicit non-success guarantees of SR-CW-006/018/042/087 SHALL apply when a resource limit is reached. | SR-CW-006/018/042/087; F-32; UC-04–07/11 | Exceed a relevant resource bound during interpretation, transformation, discovery or export. Report the affected limitation/outcome; preserve exact successful independent results and distinguish incomplete search evaluation from a complete negative result. |
| SR-CW-109 | Long-running operations SHALL have distinguishable in-progress, successful and unsuccessful states. | PG-04; UC-02/04–07/11/13; material operation outcomes | During a representative long-running operation, distinguish pending execution from established success or failure. No specific progress percentage, scheduling or execution architecture is prescribed. |

### Reliability and integrity

| ID | Requirement | Basis | Verification criteria |
|---|---|---|---|
| SR-CW-110 | Failure of an individual operation or exhaustion of its available resources SHALL NOT compromise integrity of previously successfully retained data. | SR-CW-013/020/021/049; UC-04/08; W6 | Induce operation failure or resource exhaustion; previously retained values and their captured context remain intact. Distinguish the failed operation from independently retained successes. |
| SR-CW-111 | Concurrent admissible actions SHALL NOT cause undetected lost changes, data corruption or false confirmation of successful outcomes. | UC-03/08/10/15; SR-CW-051/054/074/077 | Exercise concurrent changes to the same eligible metadata or collection and concurrent independent saves; outcomes do not silently lose accepted changes, corrupt content or claim unestablished success. No particular concurrency mechanism is required. |
| SR-CW-112 | The system SHALL NOT admit a protected action requiring mandatory accountability if inability to establish that accountability is known before the protected effect. If an unexpected accountability failure occurs after an effect, the system SHALL distinguish the established or uncertain outcome from fully accountable success and preserve available evidence for reconciliation. | F-15; SR-CW-100/101; UC-01–15 | Simulate known inability to establish mandatory audit before export disclosure or a material state change; the protected effect does not occur. Simulate unexpected audit failure after an effect; report the established or uncertain outcome within permitted visibility, retain available evidence for reconciliation and do not imply rollback or fully accountable success. Detailed fault handling belongs to CAP-11/13. |

### Security

| ID | Requirement | Basis | Verification criteria |
|---|---|---|---|
| SR-CW-113 | The system SHALL preserve confidentiality and integrity of source data, normalized values, authority information and accountability evidence throughout retention, processing and transfer, in addition to the action and disclosure controls SR-CW-093–099/104. | CAP-11/13; SR-CW-093–099/104 | Attempt unauthorized access or modification of protected information during retention, processing and transfer through applicable channels; confidentiality and integrity are preserved. Reuse scoped authority requirements rather than defining a separate grant model. |
| SR-CW-114 | Authentication information and source-access secrets SHALL NOT be disclosed through ordinary source descriptions, diagnostics, discovery results, accountability records or export. | F-26/51; CAP-13; UC-01/02/11/13 | Exercise source access, native-content search, previews, failure reporting and export with protected credentials. Ordinary handling does not expose protected authentication information or source-access secrets, including secrets embedded in raw evidence. Authorized original raw-evidence retrieval remains subject to applicable sensitive-content controls; preserve original content rather than silently rewriting it. |
| SR-CW-115 | Processing submitted source content SHALL NOT confer authority on that content to initiate unintended system actions. | UC-02/04; SR-CW-093–096 | Submit content containing instructions or constructs outside its supported data interpretation. Processing does not treat the content as a trusted actor or execute unauthorized actions; applicable raw retention and interpretation failure guarantees remain intact. |

### Retention conditions

| ID | Requirement | Basis | Verification criteria |
|---|---|---|---|
| SR-CW-116 | The system SHALL support application of independent retention policies to raw snapshots, normalized snapshots and accountability records. | SR-CW-022/102/104; F-28/15 | Apply differing retention conditions to each category; their respective expiry/deletion behavior follows applicable policy without assuming identical lifetimes. |
| SR-CW-117 | The independent retention and semantic integrity guarantees SR-CW-010/022/050/056/082 SHALL apply to policy-driven expiry or deletion as well as explicitly initiated lifecycle actions. | SR-CW-010/022/050/056/082; Domain Model | Expire original evidence while related normalized or named values remain retained; their coverage and captured historical context do not change, and material evidence limitations are exposed. |
| SR-CW-118 | Material conditions under which working and retained values cease to be available SHALL be defined and disclosed under SR-CW-044–046/050/055 in the applicable scope. | SR-CW-044–046/050/055; UC-08–10 | Inspect applicable availability conditions before relying on future retrieval. Foreseeable user-initiated loss follows SR-CW-045; unknown recovery outcomes are not represented as guaranteed availability. |

### Usability and task effectiveness

| ID | Requirement | Basis | Verification criteria |
|---|---|---|---|
| SR-CW-119 | The system SHALL support successive steps of covered scenarios without requiring re-entry of already available data eligible for reuse. | PG-04/10; OS-05; S1–S6; W4–W6/W9; SR-CW-024/043/079 | Complete representative multi-step tasks using selected available input and intermediate values, including retained references after interruption, without mandatory re-entry or saving after each step. |
| SR-CW-120 | The system SHALL provide sufficient information to distinguish inputs, operation results, retention status, material failures and interpretation limitations. | UC-01–15; SR-CW-008/042/044/063/070/092 | In representative successful, failed and partially evaluated scenarios, identify the affected input, result and its status/limitations without confusing absence, empty coverage, unavailability and failure. Validate task understanding with representative users under the later operating profile. |

### Operating profile — open parameters

The following characteristics require evidence-based definition before quantitative verification or an implementation acceptance claim. No numeric value is approved by this block.

| Characteristic | Measure | State |
|---|---|---|
| Raw snapshot size | Bytes | TBD |
| ACL count in one snapshot | Objects | TBD |
| Native ACL size | Rules | TBD |
| Normalized set representation size | Regions | TBD |
| Simultaneously processed operand and result count | Sets | TBD |
| Retained corpus size | Snapshots, objects, bytes | TBD |
| Normalization duration | Time under defined workload | TBD |
| Mathematical operation duration | Time under defined workload | TBD |
| Discovery duration | Time under defined corpus and criteria | TBD |
| Concurrent users | Active users under defined workload | TBD |
| Retention and working-value availability conditions | Time and applicable conditions | TBD |
| Recovery of retained data after failures | RPO/RTO under defined failure assumptions | TBD |

Use representative input distributions, including overlap, correlation and output expansion complexity, not merely rule count. Define the measurement environment, supported workload and required outcome before setting thresholds. Mandatory logical integrity and confirmed-retention guarantees are not weakened by unresolved disaster-recovery targets.

### Task validation and scope

Evaluate S1–S6 and W1–W9 using task completion and result correctness, end-to-end task time, avoidable re-entry/manual intermediate work, reuse of accumulated materials, and retention/recovery outcomes. W9 requires empirical evidence at realistic corpus scale; S5 is conditional on multiple supported normalization types. No claim of measured usability, performance or recovery is made. No high-availability architecture, clustering, distributed transaction design, mandatory persistent work session or new quality framework is selected.

SR-CW-106–120 cover the remaining qualitative quality and operating-condition obligations while explicitly retaining unresolved quantitative parameters. SR-09 must distinguish target requirements sufficiency for further modeling from readiness for delivery acceptance and identify material unresolved dependencies. No accepted OpenSpec specification or upstream model is changed.

## SR-09 — Integrated adequacy and traceability review

**Status:** coordinator review completed at [400aeb9a](https://github.com/lehater/napms-2/commit/400aeb9a87a21c3dd7fe286b36f0782e16a1a0ea); all six correction proposals subsequently owner-approved and incorporated. The original findings below are retained as historical review evidence; see their disposition. Independent review remains pending. Scope: static requirements analysis only.

### Review method and result

Reviewed all 120 statements against the accepted bounded Functional Model, Domain Model and Use Case Model, and their product, operational and research bases; inspected verification criteria and the five existing accepted OpenSpec specifications. Checked unique consecutive requirement identifiers, populated basis/verification fields, consistency of the working-branch baseline and canonical artifact placement. No implementation assessment, execution of tests, delivery selection or architecture choice.

Result: the existing catalog covers the independent Workbench actor goals and core mathematical and lifecycle invariants. No critical contradiction requiring a change to the Capability Map or mathematical model was found within this scope. Four material clarifications and two minor refinements were proposed before independent review and have subsequently been incorporated. This is a coordinator-side assessment, not an independent ACCEPT or a claim that every quantitative criterion is already executable.

### Reverse traceability — responsibilities and actor goals

SR-CW identifiers below are abbreviated to their numeric suffixes; shared SR-01, SR-07 and SR-08 guarantees apply wherever relevant.

| Responsibility / capability | Functions | Principal requirements |
|---|---|---|
| CAP-06.07 source management | F-51 | 009–010 |
| CAP-06.08 acquisition, retention and retrieval | F-27/28 | 011–016, 021–022, 116–118 |
| CAP-06.09 normalization | F-29/30 | 001–008, 017–022, 121 |
| CAP-06.10 external representation | F-33 | 083–092 |
| CAP-12.01 set lifecycle | F-31 | 043–057 |
| CAP-12.02 set transformation | F-32 | 001–008, 023–042 |
| Shared discovery, profiling and curation | F-52/53/54, F-28/31/32 as applicable | 058–082 |
| CAP-13 applicable authority | F-24/25/26 | 093–099, 113–115 |
| CAP-11 applicable accountability | F-15 | 100–105, 112, 116 |
| Operating conditions and task effectiveness | Applicable cross-cutting guarantees | 106–120 |

| Use case | Principal requirements | Assessment |
|---|---|---|
| UC-01 Manage Data Sources | 009–010 | Source identity and independent snapshot lifecycle. |
| UC-02 Acquire Source Data | 011–014 | Registered and direct acquisition, provenance, independent outcomes. |
| UC-03 Access Source Snapshots | 015–016, 022, 073–075 | Retrieval, local object selection, evidence limitations and descriptive edits. |
| UC-04 Normalize Source Data | 017–022, 121, 001–008 | Complete type-specific interpretation and retention, including explicit observed-coverage semantics. |
| UC-05 Restructure Communication Set | 025, 032–034, 040–042 | Equivalent coverage and independent outcomes. |
| UC-06 Derive Communication Set | 024–031, 038–042 | Exact operations, split and reusable outputs with shared predicate semantics. |
| UC-07 Compare Communication Sets | 035–037, 039, 041–042, 005/007 | Relations, fragments, expectations, contextual limits. |
| UC-08 Save Communication Set | 043–052, 057 | Explicit independent retention and uncertain outcome. |
| UC-09 Access Saved Communication Sets | 046, 050, 053 | Exact identity and reuse across interruptions/source expiry. |
| UC-10 Manage Saved Communication Sets | 054–057 | Descriptive changes, explicit deletion and independent outcomes. |
| UC-11 Export Normalized Data | 083–092 | Faithful representation, contextual limitations and failure boundaries. |
| UC-12 Create Communication Set | 001–003, 023–024 | Complete direct admission without mandatory persistence. |
| UC-13 Discover Data by Content | 058–065 | Corpus, native/semantic search and reference relations with shared predicate semantics. |
| UC-14 Explore and Profile Data | 066–072 | Composition, context, task fitness and scope refinement. |
| UC-15 Organize Workbench Materials | 073–082 | Independent descriptions and curated references, no implied union or authority. |

PG-04 and PG-10 are the principal candidate product-goal bases, supported by source intake, semantic transformation, discovery, reuse and SR-CW-119/120. OS-05 is the primary operational scenario. The independent Workbench contributes to PG-05/09 and other adjacent outcomes but does not establish their complete coverage. PG-08 is supported through scoped accountability. Product Goals and Operational Scenarios retain their existing proposed status. The roadmap priority discrepancy for the integrated domain-assisted direction is already identified; it remains separate product work, not an expansion of this requirements catalog.

### Scenario and research disposition

| Check | Principal requirements | Assessment |
|---|---|---|
| S1 Optimize one ACL and convert | 016, 018–019, 032–034, 083–092 | Covered at target depth; concrete supported format and operating profile remain open. |
| S2 Combine ACLs and convert | 016, 005/007, 026, 038, 083–092 | Covered; mixed assertion and source context preserved. |
| S3 Derive coverage from observed traffic | 011–018, 020–021, 121, 007, 024–030, 083–092 | Explicit observation-to-coverage guarantee and verification criteria; concrete format and operating profile remain open. |
| S4 Repeat normalization without reacquisition | 015, 020–022 | Covered; original availability is a precondition. |
| S5 Independent routing success and ACL failure | 018–021, 008 | Conditional: normalization independence is required; routing support is not committed in this slice. |
| S6 Direct valid normalized input | 001–003, 023, 025, 047–053, 085 | Covered, including empty valid values and no fictitious source. |
| W1 Discover and select | 058–065 | Covered with explicit nonempty-intersection matching and exact fragment extraction. |
| W2 Characterize unfamiliar data | 066–072 | Covered at agreed minimum profile depth. |
| W3 Compare with context limits | 005/007, 035–037, 071 | Covered; mathematical findings do not establish policy discrepancies. |
| W4 Construct and reuse alternatives | 023–031, 043, 047, 119 | Covered; no mandatory intermediate saving. |
| W5 Reuse separate results, restructure exactly | 031–042, 043–045 | Covered. |
| W6 Save and reuse after source expiry | 022, 046–057, 069, 117 | Covered; reduced verifiability is visible. |
| W7 Distinguish invalid, absent, empty, inaccessible and unevaluated | 002–003, 008, 013–021, 064, 092, 097, 108 | Covered through explicit outcome distinctions. |
| W8 Faithful external conversion | 083–092 | Covered at target depth; format support remains open. |
| W9 Reuse at realistic corpus scale | 053, 058–065, 076–082, 106–109, 119–120 | Functional path covered; empirical effectiveness and quantitative bounds remain unresolved. |
| W10 Integrated domain-assisted Workbench | Subsequent CAP-07/01/02 and applicable adjacent capabilities | Explicitly outside the independent slice; prioritized subsequent product modeling. |

Research disposition is consistent with the accepted Use Case Model: R01–04 map to 009–022 and 121; R05/R18 to 058–065; R06–07 to 066–072 and 037; R08–09 to 054/073–082; R11–19 to 023–043; R20 to 047–057; R27 to 083–092; R28 to 037. R21 is bounded to saved checkpoints and loss boundaries (043–046, 051–052), not recovery of all unsaved state. R23 covers material context and evidence limitations (007, 012, 021–022, 048/050, 069, 088), not mandatory per-region lineage or complete derivation history. R10 saved criteria and R22 procedure replay remain deferred. R24–26 belong to W10 subsequent integrated modeling. No research goal is silently converted into a delivery commitment.

### Original findings and proposed corrections (historical)

| ID | Priority | Finding and consequence | Proposed correction at the original review checkpoint |
|---|---|---|---|
| SR09-01 | P1 | The mandatory data types and representation classes are established, but the minimum communication semantics remain phrased as candidates in SR-01. Without a minimum, support can be claimed for an arbitrarily narrow IPv4 subset and the basic scenarios cannot be evaluated meaningfully. | Explicitly require IPv4, TCP/UDP with applicable source/destination port ranges, and unambiguous protocol-only selectors without restricting their meaning to the currently detailed parameter subset. Keep IPv6 deferred and ICMP type/code or additional conditions as candidates. Require at least one practically usable supported source format per mandatory normalization type and at least one format per mandatory representation class; identify concrete formats in subsequent bounded source/consumer analysis. No universal representability in every format or release selection is implied. |
| SR09-02 | P1 | Observed communications are a mandatory normalization type, but SR-CW-018/019 verify general interpretation and ACL semantics without an equally explicit observation-to-coverage guarantee for S3. An implementation could lose joint correlations, turn unknown parameters into wildcards or extrapolate beyond evidence while appearing to satisfy a generic test. | Add a focused observed-data normalization obligation (new stable identifier if approved): derive exactly the coverage warranted by admitted observation facts and their resolved interpretation; preserve joint correlations, known scope, observation period and sampling/aggregation limitations. Do not extrapolate to unobserved, configured or authorized coverage. Unknown membership-affecting data prevents a claimed complete interpretation. Add S3 positive and negative criteria. |
| SR09-03 | P1 | SR-CW-030/061/065 allow field/range predicates but do not distinguish an overlapping region, a wholly contained region, and a region containing the query. A search and its derived fragment could use different meanings. | Define a supported field criterion as a coverage predicate over joint communication dimensions; matching objects have nonempty intersection with that predicate, and requested matching fragments are the exact intersection. Expose equality and directional inclusion as explicitly selected reference-set relations (SR-CW-062). Empty sets and unevaluated candidates retain their distinct meanings. No new query language or algebra. |
| SR09-04 | P1 | SR-CW-112 prohibits claiming fully successful completion when mandatory accountability is unavailable, but does not prevent knowingly unauditable material effects, especially irreversible external disclosure. Reporting failure after disclosure is insufficient. | Clarify that an action requiring mandatory accountability is not admitted when inability to establish that accountability is known before the protected effect. If an unexpected failure occurs after an effect, disclose its established/uncertain outcome within permitted visibility and preserve evidence for reconciliation; never imply rollback or fully accountable success. Detailed fault handling belongs to CAP-11/13. No transaction or storage mechanism is selected. |
| SR09-05 | P2 | Scoped authority is generally covered (093–099/113), but current criteria do not exercise a restricted operand in multi-input processing or an attempt to use derived-value access as an implicit authority grant. | Strengthen negative verification criteria under 094/097/098: no unauthorized operand processing or result disclosure through aggregation, saving, search or export; independently authorized access to a derived value does not automatically grant original access. Do not introduce mandatory permanent inheritance of all source grants. Clarify 114 that access credentials/secrets are protected during ordinary handling, including native-content search; preserve authorized original evidence without silently rewriting it. |
| SR09-06 | P2 | Several shared guarantees recur at operation-specific or quality level (025/091; 031/041; 054/073–074; 006/108; 097/104/113; 022/050/117; 044/118). General/specialized obligations are mostly complementary, but repeated normative wording can drift. | Preserve stable identifiers and specialized verification criteria; clarify general-to-specific dependency and use references rather than duplicate definitions, particularly metadata immutability and independent retention. Keep 113 as protection across handling, not merely a repeat of action visibility. Do not delete requirements solely to reduce the count. |

No P0 or P3 findings were recorded. The original P1 findings blocked the integrated baseline recommendation until correction; they did not invalidate the accepted functional/domain models.

### Owner-confirmed correction disposition

| Finding | Disposition | Canonical correction |
|---|---|---|
| SR09-01 | RESOLVED (coordinator) | SR-CW-002/017/083 and support scope in SR-01/02/06: minimum IPv4, TCP/UDP, protocol-only selectors; at least one supported usable format per mandatory normalization type and representation class. |
| SR09-02 | RESOLVED (coordinator) | SR-CW-121 in SR-02: exact observed coverage and positive/negative S3 criteria. |
| SR09-03 | RESOLVED (coordinator) | SR-CW-030/061/065: joint predicate, nonempty intersection for object matching, exact intersection for derived fragments; reference relations remain explicit in 062. |
| SR09-04 | RESOLVED (coordinator) | SR-CW-112: deny known unauditable protected effects before execution, preserve evidence and distinguish uncertain effects after unexpected failure. |
| SR09-05 | RESOLVED (coordinator) | SR-CW-094/097/098/114: restricted-operand and derived-disclosure checks, secret protection in native-content search and authorized original evidence handling. |
| SR09-06 | RESOLVED (coordinator) | SR-CW-041/054/091/108/113/117/118 reference shared guarantees and preserve specialized verification. No existing ID removed or renumbered. |

SR-CW-121 is placed in its owning normalization block; identifiers are stable identities, not document order. The corrected catalog contains 121 requirements. Independent review must assess the corrections and integrated adequacy rather than rely on coordinator dispositions.

### Existing obligations, open decisions and readiness

Checked the existing access-requests, access-decisions, policy-export, access-requests-web-ui and local-dev-runtime specifications at the reviewed SHA. The independent Workbench does not change exact access-subject identity, source-only request admission, historical author visibility, separate authorized terminal decisions, canonical Rule semantics, both-resource scope for policy export, coherent current evaluation, READY/INCOMPLETE semantics or existing trusted-actor/runtime/channel obligations. SR-CW-086/087 concern valid normalized subjects, not incomplete policy materialization rows. The target model does not supersede accepted obligations.

The following decisions remain explicitly open, rather than implied by accepted qualitative requirements:

- Source/representation support: concrete vendor/native formats, observed-data representation and acquisition methods, supported protocol/condition combinations beyond the minimum, target interpretation contracts and context delivery. Resolve before selecting dependent adapter/interface obligations or claiming scenario acceptance.
- Shared authority and audit: concrete grant/visibility semantics, event retention and exceptional reconciliation behavior. Refine in CAP-13/CAP-11 while preserving SR-07 constraints.
- Operating profile: representative datasets, overlap/output expansion, workload, capacity, time, retention/availability conditions, concurrency and recovery assumptions. SR-CW-106/107/118 and quantitative verification remain parameterized; no numeric acceptance target is established. Resolve before a corresponding delivery or empirical validation claim.
- Product alignment and W10: reconcile the Roadmap and Goals, then elaborate the domain-assisted scope separately; no expansion of independent Workbench requirements or AS-IS assessment.

The corrected catalog was found sufficient by the bounded target requirements review (see SR-10). It is not yet a complete delivery-ready quantitative specification. Do not infer MVP scope, implementation choices or empirical performance from this review.

### Historical pre-review checkpoint and verification limitations

The original review read-back confirmed 120 unique IDs and populated basis/criteria. The corrected catalog adds SR-CW-121 without renumbering existing requirements. At this historical checkpoint the final commit, requirement identities, traceability and changed-file boundary were to be verified before opening the Draft PR. Local git diff --check and OpenSpec CLI checks had not been executed. Subsequent independent review, owner acceptance and integration evidence are recorded in SR-10; no implementation acceptance follows.

## SR-10 — Independent review disposition

Independent [ACCEPT review](https://github.com/lehater/napms-2/pull/211#issuecomment-7747138064) at `a9e7cd89491cb494a88b27246797e587ea3de90a`: P0/P1/P3 zero, five nonblocking P2 findings. Owner approved targeted corrections. Final owner acceptance and conditional merge authorization were received. Subsequent [Verify run #49686378692](https://github.com/lehater/napms-2/actions/runs/49686378692) passed on final PR HEAD `5a1d3c2999d55eff4887c5a3d0786a39093ae25a`: changes, validate (including OpenSpec), semantic-contract and ci-required succeeded; application/web skipped for docs-only. PR #211 was squash-merged as `f977286d07df9372a9cdb8cc564608606dec07a5`.

| Finding | Correction |
|---|---|
| IR211-01 | SR-CW-021: complete empty versus established absence. |
| IR211-02 | SR-CW-007/023: contextual comparability and unsupported direct assertions. |
| IR211-03 | SR-CW-035/037/062: empty-set relation boundaries. |
| IR211-04 | SR-CW-053: independent retrieval outcomes and dependent-operation distinction. |
| IR211-05 | SR-CW-083: joint end-to-end format support witness before concrete scenario acceptance. |

No new requirement identities, format selection or implementation obligations beyond the agreed refinements. Independent ACCEPT applies to the reviewed HEAD; targeted coordinator verification of the corrections was recorded at `3abfa7b1` before final integration. For any further material change, apply the current engineering review rules.

## SR-11 — Source-preserving comparison and domain-data matching (DRAFT)

**Status:** DRAFT — proposed target extension/revision following the owner's clarification of matching as a tool rather than automatic semantic recognition. SR-01–10 retain the accepted independent Workbench baseline (121 statements unchanged). [PR #218](https://github.com/lehater/napms-2/pull/218) and [PR #220](https://github.com/lehater/napms-2/pull/220) are the prior model and catalogue boundary. This refinement proposes reuse of UC-07 for two-artifact comparison and UC-16 for artifact/catalogue comparison, with UC-17's explicit subset outcome reused through UC-06. It does not create a capability, change accepted OpenSpec obligations, select an implementation or manage catalogue content.

### Shared partition and source membership

| ID | Proposed target requirement | Immediate basis | Verification criterion |
|---|---|---|---|
| SR-CW-122 | The system SHALL support explicitly requested comparison of two eligible communication artifacts (UC-07) and comparison of selected communication coverage with accessible catalogue data (UC-16), using a common source-preserving sectorization contract. Catalogue changes and ordinary set operations SHALL NOT automatically invoke catalogue comparison or re-sectorization. | UC-07/16; F-06/32; SR-CW-024/025 | Select two eligible artifact values; separately select an artifact and its accessible domain input. Obtain independent comparison results with attributable input membership. Process only a user-selected portion when requested. A catalogue change or independent set operation does not rebuild the comparison. |
| SR-CW-123 | For domain-data comparison, the system SHALL use accessible resources with address realizations and associated known relationships, preserving explicit roles, coordinate scopes and source identities. Inputs without a resource address SHALL NOT ground address-based matching. | UC-16 step 2; F-06; Domain Model: partial facts | A resource with a known address and no deployment supplies an address fact. A deployment without a resource address cannot establish an address candidate. Two independent addressed resources do not by themselves establish a directed communication pair. A profile revision between component roles and multiple deployments per role may provide candidates for existing artifact sectors but not independent catalogue coverage of all deployment combinations. Preserve actual roles when present; a role-neutral resource address is evaluated for either side without asserting a new catalogue role. |
| SR-CW-124 | The system SHALL partition comparable input areas symmetrically in their determinate typed coordinate scope, retaining partial input facts and their original membership references without interpreting absent fields as unrestricted selectors or complete communications. | UC-07/16; F-06/32; Domain Model: partial facts and typed comparison scopes; SR-CW-002/004/006 | Compare the artifact's source /25 with an overlapping domain /24: the common address fragment and residual domain /25 both refer to the original domain input, while the residual alone does not establish a directed communication. Partial role/traffic facts may refine existing communication coverage, but cannot create unrelated complete address pairs or protocol/port combinations. Already explicit concrete directed descriptions retain their warranted coverage and independent source membership. For a profile with two independently deployed instances per role, no four-pair catalogue set is manufactured solely from the profile and placements; an existing artifact pair can still match the profile where appropriate. |
| SR-CW-125 | For successful comparison of compatible complete communication inputs, the system SHALL return pairwise-disjoint joint-space sectors covering exactly their union. For each sector it SHALL retain all covering source-qualified input region references; the sectors attributable to each input SHALL reproduce that input's coverage. | UC-07/16; F-32; Domain Model: source-preserving sectorization; SR-CW-004/006/034–036 | Use A and B with overlap and both unique portions, including overlapping rules within A. Verify disjointness, union equality, all contributing rule references, and recovery of A and B from source membership. With equal marginal projections but different source/traffic correlations, no fabricated cross-product appears. For domain comparison recover the selected artifact coverage independently of domain-only facts. Inability to partition exactly is explicit non-success. Swap operand labels: extensional coverage by each input membership class is preserved; identical region representation is not required. |

### On-demand matching, association and retention

| ID | Proposed target requirement | Immediate basis | Verification criterion |
|---|---|---|---|
| SR-CW-126 | For a finished communication sector, on demand, the system SHALL search current accessible catalogue records for full containment of its source and destination address ranges independently; only matched resources shall ground a search for traffic candidates through role-consistent deployed components and actual directed relationships with fully covering applicable traffic. The system SHALL distinguish full, partial, multiple and absent correspondences without automatic ranking. | UC-16 steps 5–6; F-06; Domain Model: current candidate derivation | For a host-sized sector, a HOST and a containing PREFIX can both match; a partial overlap is not an eligible whole-sector link. If neither side matches, no traffic-only search occurs. Match a compatible directed two-sided revision; reverse the participants, change protocol/ports, or use unjoined deployments. Full correspondence is not established by these mismatches; address-only and genuine one-sided candidates remain available. No specificity, priority, confidence or default selection is asserted. |
| SR-CW-127 | The system SHALL allow a user to explicitly choose, replace or remove at most one eligible stable catalogue reference for each complete communication sector, or leave it unassociated. It SHALL distinguish calculated source membership, current candidate findings and retained user choices, without automatically selecting any candidate. | UC-16 steps 5–7; Domain Model: scoped comparison result | Inspect zero, one or multiple candidates: no link is installed until an explicit choice. Replace and remove a link without losing geometry or changing catalogue data. Do not mix attributes from unrelated records or infer a relationship not present in the catalogue. When a record matches via multiple roles or deployment paths, retain only the chosen record identity and show the applicable current alternatives; do not treat selection of that record as selection of any particular path or confirmed pair. |
| SR-CW-128 | The system SHALL make the comparison result independently saveable and retrievable with its partition geometry, source-qualified membership in the applicable scopes and selected references, including when some or all sectors have no chosen reference. Candidate lists SHALL NOT be persisted as such; they SHALL be evaluated against the current accessible catalogue when requested. | UC-07/08/09/16; F-31/32; Domain Model: comparison value; SR-CW-043–051 | Save a partially associated comparison result; reopen it with identical sectors, source membership and selected links without mandatory re-sectorization. Change catalogue data between sessions; candidate inspection on the same sector uses current records, with no copied catalogue attributes, stored candidate list or global link store. A source membership reference records the construction input, not current eligibility. Also save a comparison of unsaved direct or working inputs, then retrieve the result after those inputs are unavailable: the input coverage attributable through retained membership remains identifiable without requiring saved originals or exposing restricted source details. After reopening, change a link in the working value and explicitly save independently; the prior saved snapshot is unchanged (SR-CW-049). |
| SR-CW-129 | A selected catalogue reference whose target is deleted, inaccessible or no longer a matching candidate SHALL remain recorded in the existing artifact; an explicit working-value edit may replace or remove it. The system SHALL distinguish these limitations as permitted by authority without silently substituting another record, declaring current validity or changing geometry. | UC-16 alternatives; Domain Model: current reference resolution; SR-CW-008/097/098 | Remove a record, revoke visibility or change its address/traffic to partial or no match. Current accessible candidate search reflects the change; the original selected reference remains (within permitted visibility), different applicable limitation indications are available, and the saved value remains usable for communication analysis. |
| SR-CW-130 | Explicit re-sectorization SHALL build a new independent result according to current input boundaries, not the old partition. A prior chosen link SHALL be carried only for an exactly unchanged communication sector with compatible interpretation and a still-eligible reference. All new, changed, split or merged sectors SHALL begin without a selected link. | UC-16 re-sectorization extension; Domain Model: comparison working values; F-06/32 | Introduce and remove a catalogue boundary. Verify current geometry and original artifact membership, while prior disjoint sectors that split or merge do not inherit links, even where an old link covers the new region. A geometrically and semantically unchanged sector can preserve an eligible prior link; if that reference is no longer eligible the new sector is unassociated. Earlier saved values are unchanged. No unique match is automatically selected. |
| SR-CW-131 | The system SHALL compare source artifact and catalogue data as supplied and SHALL NOT create or modify catalogue records, assess the real-world reliability/completeness of either input, or present matching as established real-world identity, traffic authorization or reachability. This does not waive validation of supported mathematical input semantics or disclosure of evaluation limitations. | UC-07/16 minimal guarantees; PR #220; SR-CW-007 | Compare an observed/configured artifact and catalogue facts with a missing directed relationship; show the source-grounded difference or candidate without claiming that the communication actually exists or that the catalogue is incomplete. Local choice or re-sectorization changes neither source. |

### Explicit selection and shared constraints

| ID | Proposed target requirement | Immediate basis | Verification criterion |
|---|---|---|---|
| SR-CW-132 | The system SHALL permit inspection and explicit selection of complete communication sectors in a comparison value, using their input membership and available domain information where applicable. Partial domain facts, mere candidates and unrelated or unresolved references SHALL NOT silently select communication sectors or be included as Communication Set membership. | UC-07/16; UC-06; UC-17 consolidation disposition; F-06/32 | Inspect common and one-side-only sectors, current candidates and retained links. Select sectors of interest directly. An exclusively address-scoped domain residual cannot be included as a full communication region. No implicit subject traversal or automatic inclusion based on a single link is inferred. |
| SR-CW-133 | The system SHALL provide the exact union of explicitly selected complete communication sectors as a valid independently reusable Communication Set, preserving material context and excluding unselected coverage. | UC-06/07/16; F-32; SR-CW-025/026/030 | Select the common portion, one-side-only portion, or any explicitly chosen complete sectors; derive exactly their union. Empty explicit selection or an evaluable criterion with no match yields valid empty coverage, not a failed/unevaluated result. The user can independently save, transform or export the valid derived set; partial-domain fragments never enter the export as full communications. |
| SR-CW-134 | The system SHALL apply existing scoped authority, visibility and accountability guarantees of SR-07 and relevant SR-08 security requirements to comparison, domain input access, source-membership references, current candidate inspection, selected-reference resolution and derived results. | CAP-11/13; F-15/24–26; UC-07/16; SR-CW-093–105/112/113 | An actor with access to an artifact but not a referenced catalogue record or operand does not receive protected catalogue content, protected source references or identifying diagnostic details. An unauthorized action has no protected effect. Save/export/rejection retain the existing mandatory audit scope; ordinary local inspection and working-value edits follow applicable audit policy rather than a complete operation-history store. |
| SR-CW-135 | Existing exactness, independent-availability, failure and operating-boundary guarantees SHALL apply to comparison partitions and domain matching without mandating a particular algorithm, minimal region count, candidate-ranking mechanism or quantitative threshold. | UC-07/16; F-06/31/32; W9/W10; SR-CW-006/025/043/106–110/119/120 | Exceed an established partition or candidate-processing bound: expose an attributable limitation; no approximate partition is represented as exact and earlier saved values remain intact. Independently reuse a successfully retained comparison value even before all manual choices are complete. Establish workload and output-expansion conditions for quantitative validation separately. |

### Disposition of earlier open findings and adequacy

- **DAW-SR-01 / DAW-218-03:** addressed by scope correction following the owner's support for consolidation. The actual user task is comparing input data, inspecting sectors, choosing links and explicitly selecting desired coverage. UC-17's subset outcome is retained through UC-06; a specialized subject selection relation (identity equality vs traversal) is not required by that task. The owner supported proceeding with consolidation; the revised integrated target still requires independent review and final acceptance. UC-17 remains historically identifiable.
- **DAW-SR-02:** resolved by the revised manual-choice rule, subject to acceptance of the revised target model. Neither a first run nor re-sectorization automatically selects even a unique candidate. The earlier recommendation, specificity ordering, automatic replacement and split/merge propagation rules are superseded by this proposal.
- **Partial comparison scope:** complete communication coverage and partial catalogue data have distinct semantic types. Both are partitioned within their applicable coordinate scopes, with source membership retained; partial residuals are not full communications. The exact data representation for such inputs/results and the particular reference/storage mechanism are design decisions, not assumed requirements. Candidate search uses current data and must not depend on stored construction membership being current.

| Outcome / responsibility | Requirements | Representative adequacy check |
|---|---|---|
| UC-07 and CAP-12.02 / F-32 | 122, 124–125, 132–135; reuse SR-CW-004/006/025/030/034–036 | Compare arbitrary compatible artifacts with overlapping rules and nonmatching pairs. Symmetric union partition, exact membership and source-qualified references; source assertion meaning preserved. |
| UC-16 and CAP-07 using CAP-01/02 / F-06 | 122–124, 126–131, 134 | Address-grounded partial/full comparisons, no fabricated partner, all covering candidates on demand; hand-selected link independent of geometry; no catalogue modifications or verification claims. |
| CAP-12.01 / F-31 | 128–130; reuse SR-CW-043–057 | Save incomplete selection, reopen with preserved geometry/links, candidate refresh on request, stale reference retained; explicitly rebuild rather than inherit links across changed sectors. |
| UC-06 (UC-17 outcome) | 132–133; reuse SR-CW-025/026/030 | Select complete sectors in either comparison result and derive exact reusable coverage; no specialized subject traversal. |
| CAP-11/13 and shared quality | 134–135; reuse SR-07/08 | Applicable security and audit, unavailable vs negative matches, exact failure, resource bounds, no unauthorized link disclosure. |
| PG-10, OS-05, W10 and R24–R26 | 122–135 plus applicable independent baseline | Compare two artifacts or artifact plus domain data; save/reopen, inspect/select manual links and use selected coverage for further analysis or valid conversion. No claim of source reliability, actual traffic or catalogue completeness. |

This is a coordinator-side semantic cross-check, not an independent review, delivery or implementation acceptance. Preserve accepted SR-01–10 and OpenSpec obligations; the new comparison artifact's scoped membership does not create mandatory per-region lineage for ordinary transformations. Exact physical representation, format support and operating limits remain separate engineering decisions.

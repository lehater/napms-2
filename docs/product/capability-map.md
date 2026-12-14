# NAPMS-2 — Product Capability Map

**Status:** ACCEPTED TARGET — owner-confirmed L1 revision, 2026-12-14; no implementation or release commitment. CAP-06 and CAP-12 L2 refinements reflect owner-confirmed responsibility boundaries and are pending integration. Further L2 decomposition is selective and not yet complete. Contract: [Product Capability Map](../engineering/contracts/capability-map.md).

This hierarchy describes target product abilities within [Product Vision](vision.md) and supports [Product Goals](goals.md). NAPMS-2 is the implicit root. Decomposition reflects responsibility and meaningful outcomes, not scenario sequence or implementation.

| ID | Parent | Name | Description |
|---|---|---|---|
| CAP-01 | — | Resource Management | Maintain the identity, address associations, relevant responsibility, affiliation and status of network resources needed for access management, recognition and analysis. |
| CAP-02 | — | Application Communication Management | Maintain reusable application/service communication profiles, component roles and directed interactions, and their placement on resources across independent deployments; not software deployment orchestration. |
| CAP-03 | — | Connectivity Needs and Justification | Maintain the purposes, criticality and needs that explain why network communications are required. |
| CAP-03.01 | CAP-03 | Process Management | Maintain business, technological and infrastructure process knowledge relevant to network access, including purpose, relevance and criticality. |
| CAP-03.02 | CAP-03 | Connectivity Need Management | Establish and maintain identifiable communication needs and their business or technical justification, including links to applicable processes, profiles, participants and interactions; independently of authorization. |
| CAP-04 | — | Access Request Management | Manage requests to establish, change or withdraw access, including scoped approval, attributable decisions, status, history and supported external approval references. |
| CAP-05 | — | Required Policy Generation | Calculate one required authorized policy for a selected evaluation time and scope from effective approved access changes and their validity; provide explainable scoped representations, with known addresses or explicit incompleteness and unresolved applicability. |
| CAP-06 | — | Connectivity Data Management | Manage connectivity data sources, acquire and retain source-qualified data, normalize data into appropriate semantic representations and generate faithful external representations, preserving relevant context and exposing limitations. |
| CAP-06.07 | CAP-06 | Connectivity Data Source Management | Register and maintain reusable sources of connectivity-relevant information and their available means of acquisition, independently of the infrastructure objects described. |
| CAP-06.08 | CAP-06 | Connectivity Data Acquisition and Retention | Obtain or receive, retain and retrieve identifiable raw and normalized source snapshots with their provenance, scope, time, coverage, quality and uncertainty, including one-off submissions. |
| CAP-06.09 | CAP-06 | Connectivity Data Normalization | Interpret source-native data and produce appropriate normalized semantic representations, preserving supported meaning and exposing unsupported or uncertain semantics. |
| CAP-06.10 | CAP-06 | Connectivity Data Representation | Convert normalized data into faithful supported external representations, exposing limitations without authorizing or executing configuration changes. |
| CAP-07 | — | Connectivity Recognition and Enrichment | Associate technical communications with known resources, profiles, placements, interactions and applicable purposes; expose incomplete, ambiguous or conflicting knowledge and support its authorized completion. |
| CAP-08 | — | Connectivity Analysis | Investigate communications, authorization, purpose, relevance, criticality, potential consequences and technical discrepancies using available knowledge and evidence; provide filterable domain reports and export of findings. |
| CAP-09 | — | Enforcement Applicability | Determine which enforcement devices and relevant local enforcement contexts are applicable to individual communications. |
| CAP-09.01 | CAP-09 | Enforcement Device Management | Maintain connectivity-relevant enforcement device and enforcement-context knowledge needed for applicability. |
| CAP-09.02 | CAP-09 | Policy Applicability Determination | Determine an unordered set of relevant devices and local directions using available routing evidence and authorized manual inclusion/exclusion corrections; distinguish candidate, established and unresolved applicability without claiming a traffic path. |
| CAP-11 | — | System Activity Audit | Retrieve and filter attributable records of user actions, decisions and changes within the system. |
| CAP-12 | — | Communication Set Management | Manage and semantically transform normalized communication sets independently of source and target formats, recognition and authorization. |
| CAP-12.01 | CAP-12 | Communication Set Lifecycle Management | Explicitly save, identify, retrieve, rename, delete and reuse named snapshots of normalized communication sets. |
| CAP-12.02 | CAP-12 | Communication Set Transformation | Semantically transform one or more normalized communication sets and provide normalized results without requiring persistence. |
| CAP-13 | — | User Authority Management | Manage scoped visibility, read/edit permissions and distinct request-approval authority over relevant objects and resources, including independently assigned rights and applicable authority history. |

## Scope and interpretation

- All catalogue responsibilities concern network access only. Resource identity is independent of IP assignment; handling simultaneous conflicting address assignments remains unresolved. CAP-02 maintains profiles and placement knowledge, not actual deployments. CAP-03 supports business and technical purposes; do not require artificial business processes. A need is independently recorded and does not itself authorize access. Recognized participants, interaction semantics and sufficient documented justification are required for granting access.
- CAP-04 is the sole governed mechanism for establishing, changing or withdrawing authorization, including through externally documented approval where applicable. A new approved request is required for a new authorization change; prior approved validity periods may expire according to their terms. Loss of relevance of a constituent of a need identifies access for review but does not silently withdraw an existing authorization. Resource retirement is a scenario; review and request withdrawal of affected access before treating it as no longer authorized. Retain prior decisions and independently justified coverage. Rejection of a new request is not revocation or technical denial.
- CAP-05 calculates effective authorized coverage as of a selected time; no independently edited or managed policy versions. Filter by resource, process, application, network, device and other relevant criteria. Planning views based on pending needs/requests are not current authorized policy. Preserve decision and justification history sufficient for the agreed authorization-at-date calculation; complete historical reconstruction of infrastructure and connectivity is deferred. Technical address materialization may be incomplete independently of authorization.
- CAP-06 manages reusable data sources independently of the infrastructure catalogue. CAP-09.01 owns enforcement device identity and applicability-relevant knowledge; CAP-06 references these identities when known, without duplicating their catalogue. A source may describe many devices and a device may be represented by multiple sources. One-off submissions need not register a permanent source. Repeated acquisition of distinct snapshots is in scope; scheduling is not assumed. CAP-06 handles multiple connectivity data types, including ACLs, observed traffic, routing and interface information. Normalized communication sets are one semantic representation, not a universal model for all data. Acquisition, retention and normalization are independently initiable; receipt does not require immediate normalization. Preserve acquired raw artifacts independently of available normalization support, subject to applicable retention and security constraints. An unchanged raw snapshot may be used repeatedly to produce distinct data-type-specific normalized representations, each with a reference to its source snapshot and material semantic limitations. The normalization of one data type does not require normalization of the others. Successful normalization results are retained automatically as source-derived snapshots, without a separate user save operation. Raw and normalized snapshots have independent retention policies; expiry of raw data does not by itself delete normalized evidence. Preserve source identification and expose limitations when the original evidence is no longer available. CAP-06 retains raw and normalized source states separately from user-directed derived sets (CAP-12). ACL normalization preserves effective permitted coverage using positive entries, respecting ordering, actions, default behavior and supported conditions; raw evidence preserves original syntax. Unknown or unsupported semantics remain explicit. Observed traffic, configured permissions, proposals and authorized policy may share the same communication representation without becoming equivalent assertions. Retain source provenance and relevant context; do not overwrite source states through set operations. Distinguish source evidence retention from user-directed saving of working sets.
- CAP-12 accepts and returns normalized communication sets only. CAP-12.01 manages explicitly saved named snapshots; CAP-12.02 transforms sets independently of persistence. Neither saving nor transformation requires the other. Managed version chains and automatic saving are not required. Comparison is a scenario composed of semantic set operations, not a separate capability. Coverage-preserving transformations must not change represented interactions. Attribute semantics and algorithms are subject to later analysis; no architecture or dependency is selected. Target-format conversion belongs to CAP-06.10; CAP-12 provides normalized results for that responsibility. Providing a result does not authorize or apply changes. Device-specific configuration patches and direct/delegated execution remain deferred.
- CAP-07 can identify full, partial, ambiguous and unresolved associations. Enrichment does not silently create authoritative catalogue facts or authorize access; use applicable catalogue and authority rules. Technical set operations and comparison do not require recognition. CAP-08 uses known technical and recognized information for evidence-qualified explanation, impact/relevance review and reporting. Unknown criticality or purpose is not proof of unjustified access.
- CAP-09 determines applicability heuristically, not end-to-end paths or reachability. Candidate approach: local routing evidence suggesting source and destination on different interfaces, supplemented by authorized manual inclusions/exclusions. The algorithm and exact contexts remain for later analysis. CAP-05 uses applicability to generate a device-scoped policy; CAP-06 obtains device data; CAP-12 compares comparable semantic coverage, including missing/excess coverage. Scope, direction, time, coverage and uncertainty matter; incomparable evidence is not a confirmed difference. CAP-08 supports investigation and CAP-04 supports authorization changes.
- Reconciliation, migration, resource retirement, access review and independent read-back are operational scenarios combining capabilities, not additional nodes. Migration material may be retained and annotated as source/derived sets without authorizing its contents. Unknown configured permissions do not become authorized by ingestion or disappear automatically; decisions to authorize them use requests. External changes remain outside current target responsibility; independent comparison with fresh evidence can assess conformity but not prove reachability.
- CAP-13 separates read/edit/visibility from approval and applies scoped authority consistently. CAP-11 supports investigation through the activity journal; recording attributable events is a system obligation across capabilities. Ordinary domain reporting belongs to CAP-08. No universal CMDB, IAM, BI, workflow engine or network simulation is implied.
- Accepted OpenSpec and domain obligations remain effective until explicitly amended. No delivery priority, release, algorithm, storage schema, or complete L2 decomposition is established by this map.

## CAP-06 and CAP-12 refinement basis

The owner clarified that named snapshot management and transformation have independent outcomes, that comparison reuses transformation, and that external-format conversion lies outside CAP-12. See [research PR #205](https://github.com/lehater/napms-2/pull/205) for a separate, proposed technical investigation; its hypotheses are not accepted architectural decisions. The owner also confirmed reusable sources, repeatable acquisition, distinct source and device identities, multiple normalized data types and conversion to external formats within CAP-06. The newly allocated CAP-06.07–.10 follow the previously allocated CAP-06.01–.06; retired IDs remain reserved. Earlier dispositions below preserve the preceding baseline; current successors for CAP-06.01–.04 are the applicable CAP-06.07–.09 responsibilities, for CAP-06.05 the CAP-12 responsibilities, and for CAP-06.06 CAP-06.10. Semantic comparison and external representation previously associated with CAP-10.03 now use CAP-12.02 and CAP-06.10 respectively.

## Identity and historical references

The following one-time correspondence maps all 50 capabilities in the [accepted pre-migration map](https://github.com/lehater/napms-2/blob/d17daf4796bf1c5ab1522f7beb68cde82ebb75f9/docs/product/capability-map.md) to the identifiers assigned in PR #187, before the 2026-12-14 revision, without changing names, responsibilities or parent relationships at that migration. The old `Cxx` namespace is retired for new references. Earlier definitions and retired IDs remain historical; the correspondence does not assert semantic equivalence with every earlier revision or implementation coverage.

| Previous ID (PR #185) | ID assigned in PR #187 (historical) |
|---|---|
| C47 | CAP-01 |
| C01 | CAP-01.01 |
| C02 | CAP-01.02 |
| C03 | CAP-01.03 |
| C04 | CAP-01.04 |
| C64 | CAP-01.05 |
| C48 | CAP-02 |
| C05 | CAP-02.01 |
| C06 | CAP-02.02 |
| C07 | CAP-02.03 |
| C08 | CAP-02.04 |
| C49 | CAP-03 |
| C09 | CAP-03.01 |
| C10 | CAP-03.02 |
| C11 | CAP-03.03 |
| C50 | CAP-04 |
| C42 | CAP-04.01 |
| C12 | CAP-04.02 |
| C14 | CAP-04.03 |
| C15 | CAP-04.04 |
| C43 | CAP-04.05 |
| C51 | CAP-05 |
| C16 | CAP-05.01 |
| C17 | CAP-05.02 |
| C18 | CAP-05.03 |
| C52 | CAP-06 |
| C60 | CAP-06.01 |
| C24 | CAP-06.02 |
| C40 | CAP-06.03 |
| C29 | CAP-06.04 |
| C62 | CAP-06.05 |
| C32 | CAP-06.06 |
| C53 | CAP-07 |
| C25 | CAP-07.01 |
| C41 | CAP-07.02 |
| C54 | CAP-08 |
| C19 | CAP-08.01 |
| C35 | CAP-08.02 |
| C45 | CAP-08.03 |
| C55 | CAP-09 |
| C26 | CAP-09.01 |
| C27 | CAP-09.02 |
| C56 | CAP-10 |
| C30 | CAP-10.01 |
| C46 | CAP-10.02 |
| C31 | CAP-10.03 |
| C33 | CAP-10.04 |
| C58 | CAP-11 |
| C36 | CAP-11.01 |
| C63 | CAP-11.02 |

CAP-10.05 was added in the subsequent transitional-permission proposal and has no legacy Cxx predecessor. It is retired from the current target map. All mappings above are historical; see the revision disposition below.

### Revision disposition — 2026-12-14

The [preceding map](https://github.com/lehater/napms-2/blob/8b3bd3c852466bc5462fbbb0dfc935b3c0ebbc66/docs/product/capability-map.md) preserves the 51-node baseline. Retain the established L1 IDs for the continuing core responsibilities, including narrowed CAP-04, CAP-06 and CAP-11; these are not assertions of unchanged scope or equivalent historical evidence. Allocate CAP-12 and CAP-13 to the separated responsibilities. CAP-10 is retired. Retain CAP-03.01–.02 and CAP-09.01–.02 for their continuing responsibilities; their names and descriptions clarify scope. All retired IDs remain reserved.

| Retired ID(s) | Disposition / successor |
|---|---|
| CAP-01.01–.04 | CAP-01; history retention/retrieval remains a relevant obligation. |
| CAP-01.05 | Retirement scenario using CAP-01, CAP-04, CAP-05, CAP-08 and relevant technical capabilities. |
| CAP-02.01–.04 | CAP-02; constituent responsibilities retained. |
| CAP-03.03 | CAP-03 and CAP-08; derived relevance and review; no automatic revocation. |
| CAP-04.01–.02 | CAP-13; scoped grants and enforcement of authority. |
| CAP-04.03–.05 | CAP-04; review uses CAP-08 and a new request for authorization changes. |
| CAP-05.01–.03 | CAP-05 and CAP-04; authorization history and policy calculation, not managed policy versions. |
| CAP-06.01–.04 | CAP-06; ACL semantic interpretation included in normalization. |
| CAP-06.05–.06 | CAP-12; communication set operations and export. |
| CAP-07.01–.02 | CAP-07; recognition and authorized enrichment. |
| CAP-08.01–.02 | CAP-08; impact assessment is a supported analysis scenario. |
| CAP-08.03 | Full historical reconstruction deferred; CAP-05 retains calculation of authorization at a selected time. |
| CAP-10, CAP-10.01–.02 | Reconciliation/review scenarios using CAP-05, CAP-06, CAP-08, CAP-09, CAP-12 and CAP-04 as applicable. |
| CAP-10.03 | Semantic diff and export covered by CAP-12; targeted configuration change preparation deferred. |
| CAP-10.04 | Direct/delegated execution deferred. |
| CAP-10.05 | Migration scenario using CAP-06, CAP-12, CAP-07, CAP-08 and CAP-04/05 as applicable; no independent exception authorization lifecycle. |
| CAP-11.01 | CAP-11; logging obligations and user-facing audit. |
| CAP-11.02 | CAP-08; domain reporting. |

Historical results remain bound to the capability definitions and commits at which they were produced. Existing OpenSpec and implementation obligations are not amended by this map. The preliminary review records [PR #199](https://github.com/lehater/napms-2/pull/199), [PR #201](https://github.com/lehater/napms-2/pull/201) and [PR #202](https://github.com/lehater/napms-2/pull/202) retain the earlier discussion; the later owner decisions recorded here supersede their conflicting proposals, especially automatic policy exclusion on loss of relevance.

### Earlier history (legacy identifiers)

The original C01–C38 definitions, classifications, delivery evidence and source links are preserved in the [previous map at the accepted Vision baseline](https://github.com/lehater/napms-2/blob/83bc977e150a2da1b474ecf2d2c5becc4e6c2772/docs/product/capability-map.md). The [Roadmap](roadmap.md) retains historical delivery decisions and evidence; the [capability inventory](../research/product-capability-inventory.md), [requirements traceability](../research/product-requirements-traceability.md), [user journeys](../research/user-journeys.md) and [Issue #80](https://github.com/lehater/napms-2/issues/80) retain historical references, not additional target commitments.

- C21 (configuration evidence acquisition), C22 (observed traffic evidence acquisition) and proposed C39 (external test evidence acquisition) are consolidated into new C60 (external data acquisition). C23 (file import) remains retired; its outcome is preserved by C60, C24 and C40. C21, C22, C23 and C39 are not reused. The [preceding proposal](https://github.com/lehater/napms-2/blob/209166fc8b8e9a7ff82709de4bc9703bda9517a0/docs/product/capability-map.md) preserves the proposed C39 definition.
- The [pre-audit proposal](https://github.com/lehater/napms-2/blob/78ad2ca7870af77c52bbe31fccd63df166a755f2/docs/product/capability-map.md) preserves C13, C20, C28, C34, C37, C38, C44, C57, C59 and C61. The audit consolidates C13 into C14, C20 into C19, C28 into C18, C61 into C25, C34 into the independent verification scenario using existing abilities, C38 into source producers and consumers, C37/C44 into authorized domain operations (C59 retired), and C57 into C56. None of these retired IDs is reused.
- C24 and C29 remain distinct; C29 and C32 move to C52, C33 to C56, C35/C45 to C54. C32 broadens from vendor-specific policy representation to communication set export. C31 retains and extends targeted technical correction preparation. C36 retains audit and accountability; reporting is separated as new C63. New C62 covers communication set management; new C64 covers coordinated resource retirement. The C47, C52, C54, C55, C56 and C58 names and scope reflect revised semantic grouping. Historical evidence does not establish implementation of broadened outcomes.
- The owner discussion and all A01–A29 dispositions are preserved in [audit checkpoint 1](https://github.com/lehater/napms-2/pull/185#issuecomment-7323202279), [checkpoint 2](https://github.com/lehater/napms-2/pull/185#issuecomment-7324110504) and [checkpoint 3](https://github.com/lehater/napms-2/pull/185#issuecomment-7324348662), with checkpoint 3 superseding the earlier A01/A11 proposals. Deferred questions remain for domain/functional analysis and requirements; no specification change is implied.
- Prior L1 headings and historical L3 proposals are not independent commitments under this contract.

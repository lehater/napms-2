# NAPMS-2 — Product Vision

**Status:** ACCEPTED TARGET — owner-confirmed scope revision, 2026-12-14; no implementation or release commitment. Contract: [Product Vision v0.1](../engineering/contracts/product-vision.md).

## Vision Statement

NAPMS-2 manages justified network connectivity in an organization's infrastructure. It connects business and technical intent, authorized access decisions and technical evidence throughout the lifecycle of access, from establishing its justification to generating required policy and assessing configured policy against it.

The intended change is to replace fragmented communication descriptions, approvals and technical rules with a coherent, explainable view of which access is needed and authorized, why, how it is configured and observed, and where knowledge or policy requires correction.

## Target Users

These are product roles, not an IAM or organizational model. One person may perform several roles subject to the applicable authority.

| User | Context and need |
|---|---|
| Resource and deployment steward | Maintains reliable knowledge of resources, network endpoints, addresses, placements and responsible parties; coordinates connectivity-related retirement of resources. |
| Communication profile steward | Describes and maintains reusable directed application-component interactions independently of deployments and addresses. |
| Process or need owner | Records why communication is needed, its business or technical criticality and continuing relevance. |
| Access requester | Initiates justified requests to establish, change or withdraw access within their authority. |
| Authorized decision maker | Evaluates access and its justification, makes authorized decisions and reviews continuing relevance. |
| Network policy operator | Obtains required policy, investigates discrepancies, exports policy or semantic differences for external action and reassesses configured coverage. |
| Network or security analyst | Investigates connectivity, composes and interprets technical information, identifies knowledge gaps, assesses impact and prepares connectivity reports. |
| Authority or source administrator | Maintains applicable domain authority and trusted knowledge or evidence sources and investigates data quality issues. |

The target organization is assumed to have distributed responsibility for resources, applications, business/technical processes and network access. Role allocation, scale, operating constraints and actual user outcomes remain to be validated.

## Problem and Needs

Declared business or technical intent, authorization, configured access and observed traffic are distinct facts. Treating them as interchangeable obscures the origin and continuing justification of access, creates dependence on changing addresses and makes existing infrastructure difficult to onboard or reconcile.

| Need | Beneficiary and purpose |
|---|---|
| Maintain stable resource, deployment and communication knowledge | Stewards, requesters and operators; preserve the meaning of access despite address changes or missing data, reuse profiles across deployments and manage coordinated resource retirement without overlooking affected access. |
| Understand business and technical dependencies and continuing justification | Process owners and decision makers; identify affected processes, criticality and access whose basis needs review. |
| Govern access throughout its lifecycle | Requesters and decision makers; establish, review, change and withdraw access through authorized decisions, including time-limited permissions. |
| Establish trustworthy knowledge from incomplete or conflicting sources | Stewards and analysts; normalize connectivity-relevant information into semantically faithful representations, compose and reuse suitable communication sets, recognize domain context and govern enrichment while distinguishing source assertions from accepted domain facts. |
| Obtain an explainable required policy | Operators and authorized users; understand what is authorized, why, for which scope and evaluation time and with what completeness, and obtain suitable neutral or platform-specific representations. |
| Investigate connectivity in both domain and technical terms | Responsible parties and analysts; obtain a comprehensive picture of selected communications, participants, direction, declared communication needs (where applicable), justification, authorized access, configured permissions, observed traffic and available evidence. The owner identifies demonstrated user value for this ability in NAPMS-1. |
| Assess required and configured policy | Operators and analysts; identify applicable enforcement targets, compare required and configured permissions, export required coverage and semantic differences for external action, and independently reassess fresh evidence. |
| Understand impact, history and accountability | Responsible parties, decision makers, operators and analysts; assess potential effects of changes, review decision history and authorization at a selected time, audit actions and decisions and obtain combined domain-specific reports. |
| Use connectivity knowledge and operations with enterprise systems | Administrators and operators; reuse trusted sources and external processes through the same authorized product abilities available to users, without requiring external catalogues for basic product use. |

## Expected Value

- Reuse stable communication knowledge across deployments instead of repeatedly defining access solely by IP address.
- Explain access through its subject, justification, authority and decision history, and identify access that requires review.
- Onboard existing infrastructure and externally supplied communication proposals incrementally using normalized information, domain recognition and authorized review, exposing rather than inventing missing knowledge. Distribute knowledge completion to responsible participants and support a controlled transition from existing permissions to justified authorized policy without requiring an immediate cutover.
- Provide actionable vendor-neutral and target-specific required policy with explicit uncertainty and address incompleteness.
- Distinguish intended policy from configured permissions and observed communications; reduce unexplained discrepancies through authorized decisions, external correction and independent policy reassessment.
- Understand known connectivity dependencies and historical changes, supporting accountable decisions, more informed change planning and coordinated retirement of resources, including entire sites, without overlooking affected access.
- Reuse and combine selected communication information and export useful representations independently of recognition or access authorization; provide domain-specific reporting across connectivity and policy responsibilities.

These are expected outcomes, not measured benefits, guarantees of security or reachability, or claims of implementation readiness.

## Product Concept

NAPMS-2 combines connectivity knowledge, business- and technically justified access governance informed by external information, policy generation, technical comparison and connectivity analysis. Its responsibility is limited to justified network connectivity and the knowledge and operations necessary to manage it.

### Target product scope — IN SCOPE

| Area | Conceptual responsibility |
|---|---|
| Resource and application knowledge | Maintain stable resources, endpoints and their address realization in a single non-conflicting address space; reusable communication profiles for application or service roles, directed interactions within a profile and their evolution; component placements; relevant location, affiliation, responsibility and lifecycle history. Support resource-retirement scenarios by maintaining relevant status and identifying affected access for formal review and withdrawal. Maintain only knowledge needed for connectivity management. |
| Connectivity needs and justification | Maintain business, technological and infrastructure process knowledge, purposes, communication needs, criticality, dependencies and continuing relevance as they relate to connectivity. Identify access whose justification needs review. |
| User authority and access requests | Manage scoped visibility, read/edit permissions and distinct approval authority. Establish, change and withdraw access only through approved requests; retain attributable decisions, validity and justification history, including applicable external approval references. Previously approved validity periods may expire according to their terms. |
| Required policy generation | Calculate one explainable authorized policy from effective approved access changes and validity at a selected time. Generate filtered representations for selected organizational, application, process, resource, site, network and enforcement contexts, including known addresses or explicit incompleteness and unresolved applicability. No independently maintained policy versions. |
| Connectivity information management | Acquire and retain source-qualified connectivity-relevant information, including configuration evidence from devices, backup repositories and external providers, through active acquisition or passive receipt; independently retain original artifacts. Normalize into a common semantic representation preserving source meaning, including effective permitted coverage for ACLs, with quality, time, coverage and uncertainty explicit. Create and compose suitable normalized communication sets independently of source and target formats, with explicit saving and reuse of named snapshots; preserve semantic coverage except for deliberate changes. Provide faithful neutral or supported platform-specific representations through a distinct format-conversion responsibility, whose capability placement remains open in the CAP-06 review. These operations remain independent of domain recognition or access authorization of the represented communications, subject to applicable read and export authority. |
| Connectivity recognition and enrichment | Relate normalized information to existing resources, profiles, roles, placements, directed interactions and applicable business context. Identify full, partial, multiple or unresolved associations and missing or conflicting knowledge; govern reviewable proposals for enrichment, completion and authorized incorporation into accepted catalogue knowledge. Recognition and enrichment do not themselves authorize access. |
| Connectivity analysis | Provide a comprehensive picture of selected communications using available knowledge, needs, decisions, configured permissions, observed traffic and external test evidence, distinguishing meaning and uncertainty. Assess potential effects of proposed changes without simulating network behavior; provide filterable reports and export of findings. |
| Enforcement knowledge and applicability | Maintain connectivity-relevant knowledge of network enforcement devices, policy enforcement points and their relation to network areas. Determine an unordered set of relevant devices, enforcement points and local directions using available routing evidence and authorized manual inclusion/exclusion corrections, distinguishing established applicability, candidates and unresolved applicability. |
| Policy reconciliation and migration scenarios | Compare required and configured permissions by semantic coverage using general-purpose set operations, independent of domain recognition. Identify matching, missing, excess and incomparable coverage, investigate discrepancies and export normalized semantic differences. Retain migration source and derived sets with context; authorize access only through approved requests. Concrete changes to existing device configurations and their direct or delegated application are prospective extensions, not current target responsibilities. |
| System activity audit | Retrieve and filter attributable records of user actions, decisions and changes. Recording events remains a cross-cutting obligation; domain reporting belongs to connectivity analysis. |

### Product principles and distinctions

- Access may be justified by business, technological, infrastructure or other technical purposes. A process is used when it is a meaningful part of the justification; no artificial business process is required. A need is independently recorded before a request or approval. Granting access requires sufficiently resolved participants, interaction semantics, documented purpose and applicable authorized approval. Criticality and impact are assessed where meaningful and known. The exact obligation to reference a need and representation of technical justification remain for later analysis; accepted specifications continue to apply.
- A need is not a permission; responsibility is not authority; permission to request or decide access is distinct from authority to read policy or execute network changes. Rejection of a new request does not revoke existing access or imply a technical DENY. Incomplete addresses do not invalidate authorization. Incomplete technical materialization preserves authorization but unresolved material prerequisites prevent treating the affected policy as ready for execution.
- Migration and transitional material is retained as source or derived communication sets with provenance, annotations, purpose and context. It has no special authorization status and does not bypass the ordinary request mechanism. Unknown configured coverage is not automatically authorized or removed. Migration progress can be assessed by comparing comparable sets and independently acquired evidence. No separately governed transitional-exception lifecycle is included in current target scope.
- Loss of relevance of a process, resource, application or other need constituent is distinct from authorization: identify affected access for review, but do not silently revoke permission. An approved request establishes, changes or withdraws authorization; prior approved validity periods may expire according to their terms. Preserve decision history and any independently justified coverage. Actual configuration removal remains a separate external result.
- Source-native artifacts and normalized records have independent retention policies. Expiry of an original artifact does not by itself delete its retained normalized evidence or information; provenance and the limits of subsequent verification remain visible. Exact retention periods belong to later requirements and operating constraints.
- Retain raw and normalized source data separately from explicitly saved user-directed derived snapshots; transformations need not be persisted. No managed version chain or automatic saving is required for named snapshots. ACL normalization respects permit/deny, ordering, default behavior and supported conditions, preserving effective permitted coverage in a positive-only common semantic representation. Original syntax remains in raw evidence. Unsupported semantics or uncertainty remain explicit. Observed traffic, configured permissions, proposed communications and authorized access may share a representation without becoming equivalent facts. Users may select, compose, retain, compare and export suitable sets without recognition. Recognition establishes associations and identifies gaps; enrichment uses authorized catalogue operations rather than silently accepting conflicting facts. None of these technical operations authorizes access.
- Configured permissions and observed traffic have different meanings. A configuration snapshot is evidence of configured state within its scope and time, not proof of end-to-end reachability. Observed traffic is not proof of authorization; absence of observed traffic is not proof of denial. Comparisons respect evidence type, scope, time, coverage and uncertainty; incomparable cases remain explicit. Missing or incomparable evidence and unresolved applicability must not be represented as a confirmed discrepancy warranting technical correction.
- Recognition and semantic comparison answer different questions: what known entities are associated with communications, and whether comparable configured permissions match required coverage. Recognition is not authorization. Technical comparison does not require full business context. Missing coverage, excess coverage and uncertainty can be investigated, but a discrepancy does not authorize change. Policy applicability identifies unordered relevant devices and local directions heuristically from routing evidence and authorized corrections, not traversal order, a traffic path or end-to-end reachability. Fresh comparable evidence supports independent reassessment after external changes; identical rule syntax is not required.

- Assume a single non-conflicting address space; overlapping address namespaces are outside scope. A resource may host roles of multiple communication profiles; directed interactions are defined within a profile, and placement need not imply installation of dedicated software.
- External systems may use the same authorized domain operations as product users, preserving provenance, applicable authority and domain invariants. External orchestration and integration mechanisms are not independent product responsibilities; external catalogues and processes are not mandatory for basic use. Export or technical discrepancy is not authorization to apply a change.

### Target product boundaries — OUT OF SCOPE

| Excluded responsibility | Boundary |
|---|---|
| General infrastructure and application management | Universal CMDB, general IT asset lifecycle, physical equipment disposal, application installation and deployment orchestration; only connectivity-relevant knowledge and retirement-related access review are managed. |
| General business management | Business process modeling or execution platforms and enterprise-wide business architecture management. |
| General identity and workflow management | Corporate identity lifecycle and universal IAM, generic business workflow or arbitrary request approval engines; domain authority and connectivity-specific governance remain in scope. |
| Network reachability computation and testing | Independent computation of end-to-end network reachability, determination of ordered traffic paths through devices and enforcement points, full topology discovery or modeling, route computation and active reachability testing. External test evidence and determination of unordered enforcement locations and applicable local traffic directions based on available knowledge remain in scope. These exclusions reflect substantial complexity and cost; reconsider only if demonstrated product demand, value and acceptable cost justify expanding scope. |
| General network and security operations | Arbitrary device configuration management, general infrastructure availability or performance monitoring, SIEM and IDS/IPS. Autonomous correction without established authorization is excluded. Connectivity-related evidence intake and semantic conformity assessment remain in scope; configuration patch preparation and execution are deferred. |
| Deferred connectivity extensions | Concrete changes to existing device configurations, their direct or delegated execution, separately governed transitional exceptions, and complete historical reconstruction of infrastructure and connectivity. These may be reconsidered with demonstrated need; semantic set export/diff and policy-at-date calculation remain in scope. |
| General enterprise analysis and integration | Enterprise-wide risk assessment, network failure or behavior simulation, universal BI, general integration platforms and enterprise master-data management. |

### Scope decisions and remaining uncertainties

The owner-confirmed 2026-12-14 revision supersedes conflicting scope proposals in earlier discussions. Target abilities are defined in the Capability Map; scenarios remain distinct from abilities. Direct or delegated configuration changes, targeted platform-specific patches and complete historical connectivity reconstruction are deferred. Historical authorization calculation at a selected time and decision history remain in scope. Independent reachability computation, ordered traffic paths, route computation and active reachability testing remain excluded.

Ownership of ongoing source freshness remains an open product responsibility question: NAPMS may proactively maintain freshness or rely on external refresh. In either case, acquisition exposes the age, coverage and limitations of evidence, and consumers assess fitness for their purpose. Acquisition modes and scheduling are matters for functional analysis; there is no commitment to autonomous polling or a collection subsystem. See [equipment interaction clarification](https://github.com/lehater/napms-2/pull/185#issuecomment-7324750739).

Detailed authority, address conflict handling, domain identities, interaction revisions, retirement consequences, multiple authorization bases, technical justification, temporal authorization semantics, applicability evidence and methods, source precedence, evidence retention, supported formats/providers, reporting, integrations, operational constraints and measurable goals require later analysis. Exact approved duration and withdrawal semantics must preserve the request-governance invariant. These are elaboration decisions, not implementation commitments.

### Delivery planning

The immediate goal is a useful, verifiable working increment. Equipment interaction in current target scope is read-only acquisition and semantic reassessment. Neutral and supported platform-specific policy/set export and normalized diff are supported target outcomes; producing concrete configuration patches or applying them is deferred. External changes may be independently reassessed with fresh evidence. Backend and HTTP API may be sufficient for the next delivery; delivery scope, sequencing, acceptance and production deployment belong to subsequent planning and the [Product Roadmap](roadmap.md). Server-side authority, domain invariants and end-to-end verification remain necessary.

Target scope is not a claim of implementation or a commitment to the next release. Existing OpenSpec and [domain obligations](../domain.md) remain effective until explicitly changed through the established workflow. The [Capability Map](capability-map.md) represents the revised target abilities; [Product Goals](goals.md) describes candidate outcomes, including the onboarding rationale; the Roadmap retains historical planning classifications until separately revised after separate planning decisions.

### Basis

- [Previous Product Vision and Roadmap](https://github.com/lehater/napms-2/blob/b3feecdb4c02ce40f6fdb2a1d645e5a6ed84611a/docs/product/roadmap.md) and [historical product foundation](../product.md).
- [Historical Capability Map](https://github.com/lehater/napms-2/blob/83bc977e150a2da1b474ecf2d2c5becc4e6c2772/docs/product/capability-map.md) and [User Journeys](../research/user-journeys.md): prior accepted, candidate and out-of-plan distinctions; historical scenarios are not automatic commitments.
- [NAPMS-1 strategic capabilities](https://github.com/lehater/napms/blob/42481577fab7f795cf3a2118b7b6f1c3c075d066/docs/model/strategic/capabilities.yaml).
- [Engineering Profile](../engineering/README.md) and [PR #183 disposition](https://github.com/lehater/napms-2/pull/183#issuecomment-7307210143).
- Owner clarifications and scope agreement on 2026-12-01, recorded in [PR #184](https://github.com/lehater/napms-2/pull/184); subsequent capability audit [checkpoint 1](https://github.com/lehater/napms-2/pull/185#issuecomment-7323202279), [checkpoint 2](https://github.com/lehater/napms-2/pull/185#issuecomment-7324110504) and [checkpoint 3](https://github.com/lehater/napms-2/pull/185#issuecomment-7324348662), with checkpoint 3 superseding earlier A01/A11 proposals.

- Historical transitional-permission proposal and soft onboarding discussion, 2026-12-02: [PR #189](https://github.com/lehater/napms-2/pull/189). The owner-confirmed 2026-12-14 revision replaces the separate exception lifecycle with migration scenarios and defers concrete configuration change capabilities. Earlier material remains historical evidence.

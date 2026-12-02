# NAPMS-2 — Product Capability Map

**Status:** PROPOSED — accepted target baseline from [PR #185](https://github.com/lehater/napms-2/pull/185) and identifier migration [PR #187](https://github.com/lehater/napms-2/pull/187); this revision adds transitional permission governance for joint review with [Product Vision](vision.md) and [Product Goals](goals.md) in PR #189. Contract: [Product Capability Map v0.2](../../engineering/contracts/capability-map.md).

This hierarchy describes the target abilities of NAPMS-2 within the agreed Vision, including its stakeholder needs, IN SCOPE responsibilities and OUT OF SCOPE boundaries. NAPMS-2 is the implicit root. The map describes product outcomes, independently of implementation and delivery. The Vision's product principles and current accepted specifications remain applicable; target intent does not amend existing obligations.

| ID | Parent | Name | Description |
|---|---|---|---|
| CAP-01 | — | Resource Knowledge and Retirement | Maintain dependable connectivity-relevant resource knowledge and manage coordinated retirement of resources in relation to network access. |
| CAP-01.01 | CAP-01 | Resource Identity | Establish, maintain, find and retire stable resource identities independently of changing or missing network addresses, preserving history. |
| CAP-01.02 | CAP-01 | Endpoint and Address Knowledge | Maintain logical network endpoints and their known address realization and validity in a single non-conflicting address space, preserving resource identity and making unknown addresses explicit. |
| CAP-01.03 | CAP-01 | Resource Affiliation and Responsibility | Establish the connectivity-relevant location, organizational affiliation and responsible parties for resources independently of access authority. |
| CAP-01.04 | CAP-01 | Resource History | Recover known changes in resource identity-related knowledge, endpoint addresses, affiliation and responsibility over time. |
| CAP-01.05 | CAP-01 | Resource Retirement Management | Coordinate retirement of selected resources, including a site-wide group, identify affected placements, services and access dependencies, track necessary authorized catalogue and policy actions, expose outstanding work and exceptions, and assess completeness of connectivity-related retirement. |
| CAP-02 | — | Application Communication and Deployment Knowledge | Maintain reusable application communication descriptions and relate them to actual deployments independently of individual network addresses. |
| CAP-02.01 | CAP-02 | Communication Profiles | Establish and maintain reusable communication profiles for application or infrastructure service roles, including profiles that do not represent a single installed application. |
| CAP-02.02 | CAP-02 | Application Component Roles | Describe and distinguish logical participants in a profile, including external interfaces and service roles, independently of physical placement. |
| CAP-02.03 | CAP-02 | Directed Communication Contracts | Maintain directed interactions between component roles within one communication profile, their traffic semantics and revisions so that communication intent remains identifiable over time. |
| CAP-02.04 | CAP-02 | Component Placement Knowledge | Relate component roles to concrete resources, including multiple profile roles on one resource, and maintain placements, retirement and known evolution without requiring dedicated software installation or orchestrating deployment. |
| CAP-03 | — | Business Connectivity | Establish and maintain the business context, dependencies and continuing relevance of network communications. |
| CAP-03.01 | CAP-03 | Business Process Context | Maintain connectivity-relevant business process knowledge, including responsible parties, criticality and its history. |
| CAP-03.02 | CAP-03 | Connectivity Needs | Establish and maintain identifiable business communication needs and their dependencies on application interactions and participants, distinct from authorized access. |
| CAP-03.03 | CAP-03 | Continuing Relevance of Needs | Establish the current and historical justification, attribution and continuing relevance of needs; identify affected access for review when its business basis changes or ends. |
| CAP-04 | — | Authority and Access Governance | Govern justified access throughout its lifecycle through domain-specific authority and accountable decisions. |
| CAP-04.01 | CAP-04 | Domain Authority Management | Maintain domain-specific grants, their scope, validity and history, distinguishing responsibility from authority to act. |
| CAP-04.02 | CAP-04 | Authority Admission | Determine whether an actor may perform a domain action within the applicable scope and time, including access governance, policy visibility and network change execution, independently of the traffic permission itself. |
| CAP-04.03 | CAP-04 | Access Request Management | Manage the lifecycle of identifiable requests to establish, change or withdraw access, including contextually eligible participant selection, progressive preparation and enrichment, submission and outcome tracking, with provenance, justification and explicit unresolved information. |
| CAP-04.04 | CAP-04 | Authorized Access Decisions | Record accountable decisions on access requests, including changes and withdrawals, based on applicable authority; granting access requires adequately resolved domain participants and interaction semantics and sufficient documented business or technical justification. Distinguish rejection from revocation and technical denial. |
| CAP-04.05 | CAP-04 | Access Review | Assess continuing justification and identify access requiring reaffirmation, change or withdrawal, taking account of all known valid bases without implicitly revoking permissions. |
| CAP-05 | — | Desired Policy | Maintain and explain the canonical authorized access and the required network policy independently of its technical realization. |
| CAP-05.01 | CAP-05 | Authorized Policy Lifecycle | Maintain effective and non-effective authorized access according to accepted decisions, including time-limited and indefinite permissions, expiry, changes and controlled withdrawal, independently of configured access or address completeness. |
| CAP-05.02 | CAP-05 | Policy Revision and Justification History | Recover accepted policy revisions, their decisions and justification history while distinguishing pending changes from effective authorized access. |
| CAP-05.03 | CAP-05 | Required Policy Generation | Generate explainable required policy from effective authorized access for selected domain, organizational, application/profile, resource, site, network, enforcement point, direction and evaluation-time conditions, with participant identities, traffic semantics, known addresses or explicit incompleteness, provenance and unresolved applicability. |
| CAP-06 | — | Connectivity Information Management | Acquire, preserve, normalize, interpret, compose and export connectivity-relevant information and communication sets while retaining meaning, provenance and limitations. |
| CAP-06.01 | CAP-06 | External Data Acquisition | Receive or obtain and register connectivity-relevant information from supported sources or supplied artifacts, including configurations obtained directly from devices, backup repositories or external providers, traffic, external reachability test results, communication lists, catalogue facts, requests and decisions, with identifiable source, coverage, freshness, quality and capture or submission context. |
| CAP-06.02 | CAP-06 | Data Normalization | Transform source information into reusable current or historical normalized representations preserving source semantics, including rule actions, ordering and conditions where applicable, provenance, time, coverage and uncertainty; expose unsupported, stale, conflicting or incomplete information without requiring subsequent interpretation or recognition. |
| CAP-06.03 | CAP-06 | Source Artifact Preservation | Retain and retrieve original supplied or acquired artifacts for verification and reinterpretation under independent retention policies, exposing verification limits when originals are unavailable. |
| CAP-06.04 | CAP-06 | Configured Policy Interpretation | Derive effective permitted communication coverage from suitable normalized configuration information, including previously retained or supplied normalized data, respecting applicable enforcement context, rule semantics, scope, time and coverage and exposing unsupported or uncertain interpretation. |
| CAP-06.05 | CAP-06 | Communication Set Management | Create, retain, revise and compose normalized communication sets manually or from selected suitable source and derived sets; support semantic selection, combination, intersection, subtraction, overlap elimination, consolidation and deliberate changes; retain identifiable set revisions and their provenance, preserve evidence and distinct assertion types, and preserve represented semantic coverage during overlap elimination or consolidation except for deliberate changes, without conferring authorization. |
| CAP-06.06 | CAP-06 | Communication Set Export | Produce semantically faithful neutral or platform-specific representations of selected suitable normalized communication sets, including manually composed or derived sets, independently of domain recognition or access authorization of the represented communications, subject to the actor's applicable authority to read and export the selected information; expose representation limitations without authorizing execution. |
| CAP-07 | — | Domain Recognition and Enrichment | Relate normalized connectivity-relevant information to accepted domain knowledge and enable incremental, accountable resolution of missing or conflicting domain context. |
| CAP-07.01 | CAP-07 | Domain Recognition | Associate normalized connectivity-relevant information with known resources, profiles, roles, placements, directed interactions and applicable business context, identifying full, partial, multiple or unresolved associations and missing or conflicting knowledge without conferring authorization. |
| CAP-07.02 | CAP-07 | Domain Knowledge Enrichment Governance | Govern the lifecycle of reviewable proposals to complete or correct domain knowledge, including user-supplied proposals, completion of required context and responsibility, review and authorized incorporation into accepted knowledge using existing catalogue and authority responsibilities; preserve provenance and enable repeated recognition. |
| CAP-08 | — | Connectivity Analysis | Enable investigation of known current and historical connectivity and assessment of the potential connectivity consequences of proposed changes, with evidence and uncertainty. |
| CAP-08.01 | CAP-08 | Connectivity Investigation | Provide a comprehensive picture of selected individual or scoped communications, participants, direction, applicable domain context, declared communication needs (where applicable), justification, authorized access, configured permissions, observed traffic, external test evidence and discrepancies using available knowledge and explicitly distinguishing uncertainty and assertion types. |
| CAP-08.02 | CAP-08 | Connectivity Impact Assessment | Assess potential effects of proposed changes on known communications, policies, resources and business dependencies, including criticality and uncertainty, to reduce disruption risk without simulating network behavior. |
| CAP-08.03 | CAP-08 | Historical Connectivity Reconstruction | Reconstruct and compare known historical connectivity states across catalogues, business needs, decisions, policy and evidence within available temporal coverage. |
| CAP-09 | — | Enforcement Knowledge and Applicability | Maintain connectivity-relevant enforcement knowledge and establish applicable enforcement locations and directions using available evidence. |
| CAP-09.01 | CAP-09 | Enforcement Target Knowledge | Maintain connectivity-relevant identities, scope, state and network-area relationships of enforcement devices and their policy enforcement points. |
| CAP-09.02 | CAP-09 | Enforcement Applicability | Determine, for each required communication, an unordered set of relevant enforcement devices, policy enforcement points on those devices and applicable traffic directions from available knowledge, distinguishing established applicability, candidates and unresolved applicability without determining the traffic path or computing reachability. |
| CAP-10 | — | Policy Reconciliation and Change Management | Assess differences between required and configured policy, govern scoped transitional exceptions and support justified preparation and authorized execution of targeted network policy changes. |
| CAP-10.01 | CAP-10 | Policy Reconciliation | Compare comparable required and effective configured permissions by semantic coverage within applicable scope, enforcement context and time; identify matching, missing, excess or incomparable permissions independently of domain recognition, preserving the distinct meaning of relevant observed evidence. Distinguish excess relative to required authorized policy from its disposition under applicable approved transitional exceptions; expose replacement coverage and uncertainty without treating exceptions as authorization. |
| CAP-10.02 | CAP-10 | Discrepancy Review | Support accountable review of confirmed discrepancies and evidence gaps to determine whether desired policy, technical realization or knowledge needs correction; retain the rationale without treating a discrepancy as change authorization. |
| CAP-10.03 | CAP-10 | Network Policy Change Preparation | Prepare targeted additions, removals, modifications and placement or order of rules in existing configuration to realize selected justified policy changes while preserving unaffected permissions and exposing unresolved preconditions. Respect valid scoped transitional preservation constraints and prepare safe replacement, narrowing or retirement when supported; preserve mandatory restrictions and prevent withdrawn or expired access from silently falling through to a transitional permit. |
| CAP-10.04 | CAP-10 | Controlled Network Policy Changes | Apply authorized targeted changes to network access configuration directly on supported devices or through externally delegated execution, assess applicability before execution and retain attributable operation outcomes; exclude autonomous unauthorized correction. |
| CAP-10.05 | CAP-10 | Transitional Policy Management | Govern the accountable lifecycle of explicitly accepted scoped transitional configured permissions, including individual or bulk designation, exception justification, authority, validity, preservation constraints, review of semantic replacement or controlled exclusion, and retirement with attributable evidence and unresolved conditions. Keep exceptions distinct from authorized access. |
| CAP-11 | — | Reporting and Accountability | Produce domain-specific connectivity reports and establish accountability for actions and decisions. |
| CAP-11.01 | CAP-11 | Audit and Accountability | Establish attributable history of actions, decisions and changes, including actor, time, justification and applicable authority, within available evidence. |
| CAP-11.02 | CAP-11 | Connectivity Reporting | Produce combined domain-specific reports on connectivity, policy and access governance for authorized users, drawing on relevant information and analysis across product responsibilities. |

## Scope and interpretation

- CAP-01.01–CAP-01.04, CAP-02.01–CAP-02.04 and CAP-03.01–CAP-03.03 maintain accepted catalogue knowledge, including its lifecycle and history. CAP-01.05 coordinates connectivity-related retirement of selected resources without replacing catalogue, impact, access review, authorization, policy and execution responsibilities. Retirement of knowledge or authorization is not proof of enforcement removal. Physical equipment disposal and general IT asset decommissioning are excluded.
- CAP-04.03 supports progressive preparation and candidate selection. CAP-04.04 requires an adequately resolved domain access subject and sufficient documented business or technical justification for granting access; BusinessProcess and ConnectivityNeed remain optional unless they constitute the access basis. Current specifications continue to require a Need reference until explicitly changed. CAP-03.03/CAP-04.05 identify reasons for review; CAP-04.04/CAP-05.01 govern authorization changes. Multiple legitimate domain interactions may require the same technical permission; removing one authorization must not remove coverage still required by another.
- CAP-06.01/CAP-06.02/CAP-06.03 retain source-qualified normalized data and original artifacts independently. Source quality, freshness, coverage and limitations are exposed by producers and assessed for fitness by consumers. Normalization preserves source assertions; CAP-06.04 independently interprets effective configured permissions when needed. A normalized rule list, including deny and ordering, is not necessarily an effective Communication Set. CAP-06.05 operates on suitable semantic sets, including address, protocol and port coverage, not merely textual rules; configured permissions, observed traffic, proposals and authorized access remain distinct. Selection, composition, recognition, enrichment and export need not run automatically or in a mandatory sequence. CAP-06.06 exports any suitable normalized communication set subject to the actor's applicable read/export authority, independently of access authorization of its contents and without implying authority to apply it.
- CAP-07.01 identifies domain associations and gaps; CAP-07.02 governs proposals and authorized incorporation, not automatic creation of authoritative facts. Catalogue operations retain the same invariants regardless of entry point. Authorized external consumers and UI users use the same domain operations; external orchestration is not a separate product capability.
- CAP-06.01 covers active acquisition and passive receipt independently of source type; acquisition initiators, timing and supported modes belong to functional analysis. Responsibility for proactively maintaining source freshness versus relying on external refresh remains an explicit open product question; CAP-06.01 exposes freshness and fitness limitations in either case. CAP-10.03 preparation and CAP-06.06 export support independently performed changes without requiring CAP-10.04 or device write access. CAP-10.04 remains a target capability including direct device writes; the delivery and justification of direct writes are separate assessment and planning decisions. Independent verification applies regardless of executor. See [equipment interaction clarification](https://github.com/lehater/napms-2/pull/185#issuecomment-7324750739).
- CAP-05.03 generates required policy for selected conditions, including enforcement context; CAP-09.02 determines applicability from known evidence. CAP-10.01 compares semantic coverage independently of domain recognition; unrecognized excess can be investigated through CAP-07.01. CAP-10.02 governs discrepancy disposition; CAP-10.03 prepares targeted configuration changes distinct from set export and CAP-10.04 execution. Unknown applicability, incomplete coverage or incomparable evidence must not be classified as a confirmed discrepancy or authorization. Preserve unaffected permissions and expose unresolved prerequisites.
- CAP-10.05 owns transitional exception decisions, lifecycle and preservation constraints; CAP-04.01/CAP-04.02 govern applicable authority, CAP-04.04 and CAP-05 retain ordinary domain access decisions and required authorized policy. CAP-06.04/CAP-06.05 provide semantic interpretation and set operations; CAP-10.01 provides comparable coverage and replacement assessment, CAP-10.02 reviews discrepancies, CAP-10.03 prepares changes and CAP-10.04 executes authorized changes. An approved exception preserves only its valid scoped coverage, not arbitrary future configuration changes; altered, expired or ambiguous exceptions require explicit disposition. Partial replacement need not entail physical rule splitting. Rule shadowing by another transitional rule or zero observations is not proof of authorized replacement. Assess retirement using comparable effective coverage, preserve mandatory restrictions and unaffected authorized coverage, and verify retirement independently. A read-only delivery with externally applied changes may be useful; no automatic permissive startup, authorization or autonomous removal is implied. See PG-12 in [Product Goals](goals.md).
- After authorized policy changes, independent reassessment using fresh CAP-06.01/CAP-06.02/CAP-06.04/CAP-10.01 evidence remains a product obligation, not a separate capability. Semantic conformity within the managed scope is expected after a successful unchanged round trip with complete comparable evidence; identical rule syntax or unique domain recognition is not required. Execution success is not conformity. CAP-09.02 determines unordered enforcement locations and local directions, not paths; independent reachability computation, route computation, ordered traffic paths, full topology discovery or modeling and active testing remain excluded.
- CAP-08.01 is a key product ability with demonstrated value in NAPMS-1 according to the owner; CAP-08.02 evaluates potential effects and CAP-08.03 reconstructs historical connectivity. Domain-specific history remains with the corresponding knowledge or governance responsibility. CAP-11.01 establishes accountability; CAP-11.02 provides combined domain-specific reporting without committing to specific reports, metrics, templates, scheduling or a reporting engine. Ordinary presentation/export of capability results is part of their use. Universal BI and general infrastructure, identity, workflow, monitoring, business management and integration platforms are outside scope.

## Identity and historical references

The following one-time correspondence maps all 50 capabilities in the [accepted pre-migration map](https://github.com/lehater/napms-2/blob/d17daf4796bf1c5ab1522f7beb68cde82ebb75f9/docs/product/capability-map.md) to their new identifiers, without changing names, responsibilities or parent relationships. The old `Cxx` namespace is retired for new references. Earlier definitions and retired IDs remain historical; the correspondence does not assert semantic equivalence with every earlier revision or implementation coverage.

| Previous ID (PR #185) | Current ID |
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

CAP-10.05 is a new target capability in this revision; it has no legacy Cxx predecessor. All previous identifiers and historical mappings are retained.

### Earlier history (legacy identifiers)

The original C01–C38 definitions, classifications, delivery evidence and source links are preserved in the [previous map at the accepted Vision baseline](https://github.com/lehater/napms-2/blob/83bc977e150a2da1b474ecf2d2c5becc4e6c2772/docs/product/capability-map.md). The [Roadmap](roadmap.md) retains historical delivery decisions and evidence; the [capability inventory](../research/product-capability-inventory.md), [requirements traceability](../research/product-requirements-traceability.md), [user journeys](../research/user-journeys.md) and [Issue #80](https://github.com/lehater/napms-2/issues/80) retain historical references, not additional target commitments.

- C21 (configuration evidence acquisition), C22 (observed traffic evidence acquisition) and proposed C39 (external test evidence acquisition) are consolidated into new C60 (external data acquisition). C23 (file import) remains retired; its outcome is preserved by C60, C24 and C40. C21, C22, C23 and C39 are not reused. The [preceding proposal](https://github.com/lehater/napms-2/blob/209166fc8b8e9a7ff82709de4bc9703bda9517a0/docs/product/capability-map.md) preserves the proposed C39 definition.
- The [pre-audit proposal](https://github.com/lehater/napms-2/blob/78ad2ca7870af77c52bbe31fccd63df166a755f2/docs/product/capability-map.md) preserves C13, C20, C28, C34, C37, C38, C44, C57, C59 and C61. The audit consolidates C13 into C14, C20 into C19, C28 into C18, C61 into C25, C34 into the independent verification scenario using existing abilities, C38 into source producers and consumers, C37/C44 into authorized domain operations (C59 retired), and C57 into C56. None of these retired IDs is reused.
- C24 and C29 remain distinct; C29 and C32 move to C52, C33 to C56, C35/C45 to C54. C32 broadens from vendor-specific policy representation to communication set export. C31 retains and extends targeted technical correction preparation. C36 retains audit and accountability; reporting is separated as new C63. New C62 covers communication set management; new C64 covers coordinated resource retirement. The C47, C52, C54, C55, C56 and C58 names and scope reflect revised semantic grouping. Historical evidence does not establish implementation of broadened outcomes.
- The owner discussion and all A01–A29 dispositions are preserved in [audit checkpoint 1](https://github.com/lehater/napms-2/pull/185#issuecomment-7323202279), [checkpoint 2](https://github.com/lehater/napms-2/pull/185#issuecomment-7324110504) and [checkpoint 3](https://github.com/lehater/napms-2/pull/185#issuecomment-7324348662), with checkpoint 3 superseding the earlier A01/A11 proposals. Deferred questions remain for domain/functional analysis and requirements; no specification change is implied.
- Prior L1 headings and historical L3 proposals are not independent commitments under this contract.

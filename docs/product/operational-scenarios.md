# NAPMS-2 — Operational Scenarios

**Status:** PROPOSED — operational scenarios aligned with the owner-confirmed target scope revision of 2026-12-14. Earlier proposals are retained in [PR #189](https://github.com/lehater/napms-2/pull/189). They describe intended operational use and value, not verified deployment behavior, accepted system requirements, a release commitment or an IAM/UI design.

## Purpose and minimal scenario contract

Preserve the operational context, problems, actors, intended interactions, alternatives, outcomes and rationale from product discussions. These scenarios inform stakeholder needs, [Product Vision](vision.md), [Product Goals](goals.md), [Capability Map](capability-map.md), target-state selection and later system analysis and validation. They may precede, accompany or refine those artifacts; they are not a mandatory sequential stage. One operational scenario may span several actors, many future Use Cases, external activities and a long period of operation.

Each scenario has a stable discussion identifier, title, context/problem, actors, operational narrative, expected outcome, material alternatives/constraints and traceability. Add open questions when they affect interpretation. Scenario narratives preserve owner-described examples; illustrative details and candidate formulations are not measured facts. Canonical product scope belongs to Vision, abilities to Capability Map, outcomes and candidate measures to Goals, and accepted system obligations to OpenSpec. Historical [user journeys](../research/user-journeys.md) are supplementary evidence, not automatically accepted scope. The scenarios below are non-exhaustive; deepen only as needed for a selected increment.

## OS-01 — Onboard an existing infrastructure with unknown connectivity

**Context and problem.** A previously manually managed network is connected to NAPMS-2. The domain authorization policy may initially be empty even though production services, resources, application deployments, traffic and extensive firewall configuration already exist. Existing rules may be broad, redundant, obsolete or necessary. A lack of domain knowledge does not mean the network should be closed or that existing traffic is legitimate. A newly installed enforcement device in an existing network is another starting condition (OS-02).

**Actors.** Network and security operators, source administrators, resource and deployment stewards, communication-profile stewards, business/technical need owners and authorized decision makers.

**Operational narrative.** Establish the managed scope and available sources. Acquire or receive configuration, observed traffic and available catalogue or application knowledge, through supported adapters or supplied artifacts. Preserve original evidence and its context; normalize configuration into effective permitted coverage while retaining source semantics. Recognize known participants, placements and directed interactions, expose partial/multiple/unresolved associations and identify candidate gaps. Determine responsible participants and distribute review (OS-03); enrich accepted knowledge through authorized decisions. Obtain documented justification and authorization for legitimate access through the normal governance mechanism. Use a hard or gradual external transition strategy (OS-02); export required coverage or semantic differences for external action, independently reacquire evidence and assess progress toward OS-07. The stages can overlap and proceed in parallel in different scopes.

**Expected outcome.** Existing communications become explainable and progressively governed without requiring one security operator to describe the entire network before any value is delivered.

**Alternatives and constraints.** No universal catalogue or complete source inventory is required at entry. Existing rules and observations are evidence, not authorized access. Unknown or excessive permissions require review; do not assume immediate removal or permissive startup. Scope, evidence age, coverage, uncertainty and applicable authority must be visible.

**Open questions.** Source coverage and freshness responsibility, prioritization of review, assignment of unresolved ownership and usable first delivery scope.

**Traceability:** PG-01, PG-03, PG-04, PG-09, PG-12; CAP-01, CAP-02, CAP-03, CAP-04, CAP-05, CAP-06, CAP-07, CAP-08, CAP-09, CAP-12, CAP-13.

## OS-02 — Transition from legacy or fallback permissions to justified enforcement

**Context and problem.** A new or existing firewall may contain broad, overlapping, redundant, obsolete or necessary permits whose justification is not yet known. Rare backup, emergency or recovery traffic may be absent from observations. An empty NAPMS-2 authorization policy does not imply that existing access is safe to remove or should be opened.

**Actors.** Network/security operators, resource and application stewards, process/need owners, authorized access decision makers and responsible external change operators.

**Operational narrative.** Acquire the existing configuration and retain raw and normalized semantic coverage with its source context. Create and annotate migration working sets separately from source states. Investigate and recognize communications as needed, complete relevant knowledge and establish justified access through approved requests. Generate required policy for the selected device and compare comparable sets. For example, identify missing required coverage (required minus configured), excess coverage (configured minus required) and remaining migration coverage using ordinary set operations. Review uncertainty and dependencies before selecting changes. Export required coverage or normalized semantic differences for external preparation and controlled execution. Independently reacquire fresh configuration evidence and compare again.

**Alternatives and constraints.** A planned external cutover or gradual external replacement may be chosen by responsible specialists. Retain intermediate sets, annotations, intended purpose and provenance; no separate transitional authorization or exception lifecycle is created. Migration sets do not authorize any traffic. Absence of observations, shadowing or fewer ACL lines does not prove that removing coverage is safe. Preserve independently authorized coverage and avoid inferring definite reachability or conformity where evidence is incomplete. Concrete device configuration patches, direct/delegated execution, rollback and risk acceptance are external activities in current target scope. Export does not authorize execution.

**Expected outcome.** Evidence-qualified progress toward justified access and semantic conformity, with visible unresolved coverage, attributable approvals and no automatic authorization or removal.

**Open questions.** Scope and quality of evidence, operational review responsibilities, progress criteria and external change arrangements. Earlier detailed transitional-exception proposals are preserved in [PR #189](https://github.com/lehater/napms-2/pull/189) and the [preceding scenario revision](https://github.com/lehater/napms-2/blob/8b3bd3c852466bc5462fbbb0dfc935b3c0ebbc66/docs/product/operational-scenarios.md); they are historical proposals, not current obligations.

**Traceability:** PG-03, PG-06, PG-07, PG-09, PG-10, PG-12; CAP-04, CAP-05, CAP-06, CAP-07, CAP-08, CAP-09, CAP-12, CAP-13.

## OS-03 — Distribute recognition and justification to knowledgeable participants

**Context and problem.** Technical evidence reveals communications that have not yet been explained or authorized. A central security team cannot reliably know every application deployment, dependency, business purpose or technical necessity. A resource's source-side and destination-side stewards may each hold different pieces of the answer.

**Actors.** Resource/deployment stewards for both ends, application-profile and business/technical need owners, central security analysts, catalogue reviewers and authorized decision makers.

**Operational narrative.** Select an unexplained communication or permission from OS-01/OS-02. Match it to known resources, addresses, roles, placements and profiles to the extent possible; retain alternatives and unresolved items. Identify appropriate responsible participants, assign or expose reviewable knowledge and access-related questions within their permitted visibility, and allow concurrent contributions. For example, the source steward explains why its component calls a service, while the destination steward identifies the service provided and applicable constraints. Complete or correct catalogue knowledge through authorized enrichment; resolve conflicting descriptions, identify the purpose and criticality where applicable, and distinguish necessary, unnecessary and still unknown coverage. An appropriately authorized actor prepares a request or disposition where relevant. A separate authorized decision establishes, changes or withdraws access. Track attributable contributions and unresolved responsibility.

**Expected outcome.** The organization can describe and justify connectivity in parallel at the sources of knowledge, reducing central manual effort. Security specialists focus on oversight, accountable decisions and unresolved risks instead of manually describing all flows.

**Alternatives and constraints.** Existing profile knowledge, technical service documentation or a single competent steward may be sufficient for some cases; mandatory bilateral approval of every flow is not assumed. Evidence, recognition, accepted knowledge and authorization are distinct. A participant may decline to confirm a proposed association without revoking a permission. Missing or conflicting responses remain visible; absence of a response is not a decision. Access to associated information is subject to scoped authority (OS-04).

**Open questions.** Assignment and escalation, collaboration granularity and sufficiency of evidence, conflict resolution, responsibility for shared services and exact decision authority.

**Traceability:** PG-01, PG-02, PG-03, PG-09, PG-11, PG-12; CAP-01, CAP-02, CAP-03, CAP-04, CAP-07, CAP-08, CAP-11, CAP-13.

## OS-04 — Manage connectivity for resources in one's authorized scope

**Context and problem.** A person responsible for infrastructure needs to understand its deployed components and access needs, without requiring global infrastructure visibility or central manual assistance. Resource responsibility and permission to edit are independent.

**Actors.** Resource owners, administrators, deployment and profile stewards, access requesters and decision makers. An individual may have different roles and grants for different resources.

**Operational narrative.** Enter a resource-centric workspace or equivalent authorized view. Discover resources within the user's visibility and distinguish those for which they are responsible, those they may edit, those with read-only information, and those they cannot see. Inspect resource identity, addresses/endpoints, application component roles and known placements; distinguish incoming and outgoing dependencies. Inspect applicable needs, requests and decisions, effective authorized access, required and configured permissions, observed traffic and discrepancies where authorized and evidenced. Update catalogue knowledge and describe placement only within applicable authority; create or refine a need or other documented justification and initiate an access request when permitted. Track its decision and known technical realization independently. An illustrative single resource can be read-only for its owner, editable for its administrator, and selectively readable by a remote requester who needs to identify the destination. The requester need not see unrelated interactions or confidential fields.

**Expected outcome.** Users can understand their relevant infrastructure, identify access gaps and initiate appropriate actions independently within their granted scope. Status is a coherent view of distinct facts, not one flattened access state.

**Alternatives and constraints.** A workspace is an operational concept, not a required UI screen; an API or another presentation can support the same outcome. Both incoming and outgoing dependencies matter; no source-only request model is imposed. Responsibility does not confer write or approval authority. Read access to a resource does not imply access to all its data or communications. Server-side action and data-scope enforcement remains necessary. Configured permission does not prove reachability; unknowns remain visible.

**Open questions.** Exact source/destination request authority, field/action scope, responsibility vs grants, catalogue change workflow and useful minimum presentation.

**Traceability:** PG-01, PG-02, PG-03, PG-11; CAP-01, CAP-02, CAP-03, CAP-04, CAP-05, CAP-07, CAP-08, CAP-12, CAP-13.

## OS-05 — Work with, compose and enrich communication sets independently of purpose

**Context and problem.** Operators often receive an unfamiliar ACL, observed traffic, a collection of reusable policy fragments or profiles, and manually described communications. They need to manipulate and reuse these fragments like a patchwork, without first knowing the complete business purpose or obtaining access authorization. Textual rule editing can introduce unintended coverage or lose provenance and context.

**Actors.** Network/security analysts and operators, communication-profile stewards and authorized consumers of connectivity information.

**Operational narrative.** Obtain source-qualified data and derive suitable semantic communication sets. Choose one or more sets, select subsets, combine, intersect, subtract, decompose, consolidate or eliminate overlap. Inspect an unfamiliar set, recognize available resources, application profiles, roles, interactions and business context, and attach attributable known associations without overwriting unresolved or distinct assertions. Compare the resulting set with relevant effective configured coverage to establish where and to what extent it is represented within known applicability. Explicitly save and reuse a named normalized snapshot if desired, or use a transient result without saving. Provide normalized sets for further processing or separate external-format conversion; for example, compose a candidate policy from observed flows, selected existing fragments, profiles and manual additions. Deliberate coverage changes remain identifiable; optimizations preserve represented coverage and material distinctions. If the result is to become domain-authorized access, submit it through the ordinary governed process, and export required coverage or semantic differences for separately authorized external changes when appropriate.

**Expected outcome.** A conceptual communication-set workbench reduces manual effort in analysis, semantic transformation, enrichment and preparation of reusable communication descriptions or policy candidates.

**Alternatives and constraints.** Manipulation, enrichment and comparison are independent operations; no mandatory recognition step precedes every transformation or export. ACL normalization accounts for ordered permit/deny rules, default action and supported conditions before set algebra. Preserve source evidence, provenance, semantics and distinct assertion types; observations and configured permissions are not authorization. Export does not authorize execution. No automatic saving, managed version chain, physical ACL minimization, single screen or optimization algorithm is mandated. Transformation lineage is an optional initial enhancement; semantic scope and source-evidence limitations remain material.

**Open questions.** Supported semantic dimensions, representation limits, enrichment/provenance model, operation safety and attribution when fragments overlap.

**Traceability:** PG-04, PG-05, PG-09, PG-10; CAP-06, CAP-07, CAP-08, CAP-09, CAP-12, CAP-13.

## OS-06 — Explain a communication and assess consequences of its removal

**Context and problem.** An analyst or operator is asked what a particular flow or ACL permission is for and whether it can be disabled. Address/port knowledge alone cannot explain its purpose or operational criticality. For example, a communication may be necessary for a mail service; removing it could impair mail delivery, but actual impact depends on known dependencies and alternatives.

**Actors.** Network/security analysts, operators, resource and application stewards, business or technical need owners and authorized decision makers.

**Operational narrative.** Select an observed communication, configured permission, resource, process or other scoped subject. Trace known associations through resource identities, endpoints, roles, placements, directed interactions, needs or technical purposes, decisions, effective authorizations, required policy and configured evidence. Identify applicable business processes or infrastructure/technical purposes, continuing justification, attributed criticality, alternative bases and uncertainties. Investigate potential consequences of withdrawal for dependent services and processes. Conversely, select a process or technical service and retrieve its known communications and policy realization. Provide evidence-qualified findings to the decision maker; if withdrawal is approved, follow OS-07 and preserve coverage needed by other authorizations.

**Expected outcome.** An authorized user can explain what a communication supports, why it is permitted and the known consequences of changing it; unknown, ambiguous or incomplete conclusions remain visible.

**Alternatives and constraints.** Business context is required when applicable, not invented for technical access. A broad permission may support several distinct interactions and purposes. Do not equate criticality of an entire ACL row with a single flow or process. Do not infer end-to-end reachability or certain disruption from configuration alone; known evidence and dependency alternatives constrain conclusions.

**Open questions.** Criticality attribution/aggregation, evidence sufficient for impact assessment and treatment of shared dependencies.

**Traceability:** PG-03, PG-05, PG-06, PG-08, PG-09; CAP-01, CAP-02, CAP-03, CAP-04, CAP-05, CAP-06, CAP-07, CAP-08, CAP-09, CAP-11, CAP-12, CAP-13.

## OS-07 — Continuously maintain justified access and policy conformity

**Context and problem.** The long-term ideal is a comprehensively controlled, explainable network in which all necessary authorized communications are supported and unnecessary or unjustified access is excluded. In a hypothetical stable infrastructure this target is easier to define, but in real operations resources, deployments, needs, addresses and configurations change; the target continually moves.

**Actors.** Resource/application/need stewards, access requesters, authorized decision makers, network policy operators and security analysts.

**Operational narrative.** Maintain connectivity-relevant resource and application knowledge, requirements for communications and responsibility. A new or changed need originates from business, infrastructure or other technical purpose; prepare a request, establish resolved participants and sufficient documented justification and obtain an authorized decision. Maintain effective authorizations independently of actual configuration, generate required policy and determine applicable enforcement locations from known evidence. Compare with fresh comparable configured coverage, identify matching, missing, excess or incomparable cases and retain migration working sets separately. Investigate discrepancies, use approved requests for changes to authorization, and export required coverage or normalized differences for external configuration changes; independently reassess with fresh evidence. When needs or their constituents lose relevance, assess all continuing bases and obtain a new approved request for modification or withdrawal; do not silently revoke authorization. Previously approved validity periods may expire according to their terms. Preserve independently justified coverage. Maintain history of decisions, evidence and outcomes; repeat as the infrastructure changes.

**Expected outcome.** Continually approach and maintain the North Star in declared managed scopes: justified authorized access, known purpose/criticality where applicable and verified policy conformity, with visible uncertainty and accountable decisions.

**Alternatives and constraints.** An authorized communication requires sufficient documented basis; business, infrastructure and technical purposes are legitimate, duration is separate. Unknown configured access is a review candidate rather than automatically authorized or deleted. Rejecting a new request is not revocation or technical denial. Default-deny behavior and actual blocking depend on comprehensive correctly configured external enforcement, not NAPMS alone. No independent reachability calculation, route/path discovery or active testing is implied. No guarantee that the entire network is described or all rare flows observed.

**Open questions.** Source freshness and review cadence, appropriate delivery scope, policy applicability and operational acceptance criteria.

**Traceability:** North Star, PG-01–PG-12 as applicable, particularly PG-03, PG-06, PG-07, PG-08, PG-09; CAP-01–CAP-09 and CAP-11–CAP-13 as applicable, particularly CAP-04, CAP-05, CAP-08, CAP-09, CAP-11, CAP-12.

## Basis and follow-up

- Owner's product discussions on 2026-12-02: network ideal, technical and business justification, communication-set manipulation, resource-scoped views, distributed recognition and hard/soft onboarding; recorded as proposed target narratives in [PR #189](https://github.com/lehater/napms-2/pull/189). The owner-confirmed 2026-12-14 revision supersedes conflicting proposals on normalization, request governance, migration and device configuration responsibility.
- [Product Vision](vision.md), [Product Goals](goals.md) and [Capability Map](capability-map.md): scope, outcomes and abilities remain the canonical respective artifacts.
- [Historical user journeys](../research/user-journeys.md): supplementary research only. Do not treat historical identifiers or NAPMS-1 implementation as accepted NAPMS-2 obligations.

For a selected increment, derive only the relevant Use Cases, functional/domain models, system requirements and validation evidence. Preserve links to these scenario IDs; do not create an additional workflow, release gate or duplicate requirements catalogue.

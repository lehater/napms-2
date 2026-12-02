# NAPMS-2 — Operational Scenarios

**Status:** PROPOSED — owner-derived target scenarios recorded for joint product review in [PR #189](https://github.com/lehater/napms-2/pull/189). They describe intended operational use and value, not verified deployment behavior, accepted system requirements, a release commitment or an IAM/UI design.

## Purpose and minimal scenario contract

Preserve the operational context, problems, actors, intended interactions, alternatives, outcomes and rationale from product discussions. These scenarios inform stakeholder needs, [Product Vision](vision.md), [Product Goals](goals.md), [Capability Map](capability-map.md), target-state selection and later system analysis and validation. They may precede, accompany or refine those artifacts; they are not a mandatory sequential stage. One operational scenario may span several actors, many future Use Cases, external activities and a long period of operation.

Each scenario has a stable discussion identifier, title, context/problem, actors, operational narrative, expected outcome, material alternatives/constraints and traceability. Add open questions when they affect interpretation. Scenario narratives preserve owner-described examples; illustrative details and candidate formulations are not measured facts. Canonical product scope belongs to Vision, abilities to Capability Map, outcomes and candidate measures to Goals, and accepted system obligations to OpenSpec. Historical [user journeys](../research/user-journeys.md) are supplementary evidence, not automatically accepted scope. The scenarios below are non-exhaustive; deepen only as needed for a selected increment.

## OS-01 — Onboard an existing infrastructure with unknown connectivity

**Context and problem.** A previously manually managed network is connected to NAPMS-2. The domain authorization policy may initially be empty even though production services, resources, application deployments, traffic and extensive firewall configuration already exist. Existing rules may be broad, redundant, obsolete or necessary. A lack of domain knowledge does not mean the network should be closed or that existing traffic is legitimate. A newly installed enforcement device in an existing network is another starting condition (OS-02).

**Actors.** Network and security operators, source administrators, resource and deployment stewards, communication-profile stewards, business/technical need owners and authorized decision makers.

**Operational narrative.** Establish the managed scope and available sources. Acquire or receive configuration, observed traffic and available catalogue or application knowledge, through supported adapters or supplied artifacts. Preserve original evidence and its context; normalize and separately interpret effective configured permissions. Recognize known participants, placements and directed interactions, expose partial/multiple/unresolved associations and identify candidate gaps. Determine responsible participants and distribute review (OS-03); enrich accepted knowledge through authorized decisions. Obtain documented justification and authorization for legitimate access through the normal governance mechanism. Use a hard or soft transition strategy (OS-02); prepare targeted changes, independently reacquire evidence and assess progress toward OS-07. The stages can overlap and proceed in parallel in different scopes.

**Expected outcome.** Existing communications become explainable and progressively governed without requiring one security operator to describe the entire network before any value is delivered.

**Alternatives and constraints.** No universal catalogue or complete source inventory is required at entry. Existing rules and observations are evidence, not authorized access. Unknown or excessive permissions require review; do not assume immediate removal or permissive startup. Scope, evidence age, coverage, uncertainty and applicable authority must be visible.

**Open questions.** Source coverage and freshness responsibility, prioritization of review, assignment of unresolved ownership and usable first delivery scope.

**Traceability:** PG-01, PG-03, PG-04, PG-09, PG-12; CAP-01, CAP-02, CAP-04, CAP-05, CAP-06, CAP-07, CAP-08, CAP-09, CAP-10.

## OS-02 — Transition from legacy or fallback permissions to justified enforcement

**Context and problem.** Two representative owner-described cases: (a) a new firewall inserted into a working network may already have one broad logged fallback permit followed by default deny, because required flows are not yet understood; (b) an existing manually managed firewall may have hundreds, thousands or more permissions, including wide subnets and overlapping rules. The same transition mechanism should apply to eligible scoped permissions, not just an any-to-any rule. Observation may miss annual backup, disaster-recovery or emergency access; waiting for every possible communication is impractical and a premature cutover may interrupt necessary services.

**Actors.** Network/security operators, responsible risk and exception decision makers, resource and application stewards, need owners and authorized access decision makers.

**Expected outcome.** A controlled, accountable migration from initially unknown configured coverage to justified authorization and corresponding enforcement. Preserve legitimate operations during transition to the extent supported by evidence and authorized risk decisions. Enable specialists to choose the duration, scope and exit decision rather than imposing a fixed training period. A valid transition exception is not authorization of every flow it covers.

**Traceability:** PG-03, PG-06, PG-07, PG-09, PG-10, PG-12; CAP-04, CAP-05, CAP-06.04, CAP-06.05, CAP-07, CAP-08, CAP-09, CAP-10.01, CAP-10.02, CAP-10.03, CAP-10.04, CAP-10.05.

### Onboarding strategy candidates

Two transition strategies serve PG-12. They are candidate scenarios within the proposed Vision scope revision, not approved implementation requirements.

- **Hard transition:** collect and interpret evidence, obtain domain knowledge and authorize necessary communications before a planned change to strict enforcement in a selected scope. Observation duration alone cannot establish completeness. Use profiles, owner declarations, known schedules, contingency needs and existing policy evidence as applicable; plan and authorize cutover, rollback and operational safeguards.
- **Soft transition:** preserve explicitly agreed, scoped temporary configured permissions while gradually replacing them with justified authorized coverage and deliberately excluding reviewed unnecessary or unacceptable coverage. Neither an empty NAPMS authorization policy nor enabling NAPMS implies changing existing enforcement or opening any-to-any access. Preserve existing effective permitted coverage and safeguards unless an independently authorized change is intended.

#### Soft transition: common mechanism and two representative starting conditions

The mechanism applies both to a newly installed enforcement device in an existing network with unknown communications (an explicitly risk-accepted broad logged fallback permit may already exist), and to onboarding an existing device with hundreds, thousands or potentially many more historically configured permissions of different widths and semantics. A single any-to-any permit is only a simplified special case; it is not a default deployment recommendation. No assumed device limits, performance target or observation period are established here.

Acquire and interpret the existing configuration. Identify eligible historical permit rules or their semantic coverage as candidates for a transition exception, potentially in bulk within an explicitly approved scope. Record the attributable source, enforcement context, direction, approved subject or coverage, purpose, responsible authority, validity or review/exit conditions and status. Bulk designation must not indiscriminately authorize unknown traffic or convert deny rules, mandatory restrictions, unsupported rules or unrelated controls into transitional permissions. A change to the covered rule or context must be checked against the approved exception rather than silently inheriting it.

Collect source-qualified evidence of communications relying on remaining transitional permissions, where supported by the device and available evidence. Associate evidence with the applicable rule or coverage where attribution is defensible; distinguish observation from inference and disclose gaps. Recognize, enrich and distribute review to knowledgeable parties. Obtain justified domain authorizations through the existing governance mechanism. Generate required policy and prepare controlled changes that preserve still-needed transitional coverage while introducing the authorized coverage. Independently reacquire and reassess the resulting configuration.

In an illustrative ordered first-match ACL with only permits and a final default deny, authorized permits can precede the transitional permits so that progressively fewer communications rely on the latter. Partially replaced transitional rules may remain physically unchanged; rewriting or splitting them is optional and requires demonstrated benefit and semantic safety. Do not prescribe global rule reordering: actual applicability, existing explicit denies, ordering, statefulness, translation, logging and other relevant device-specific conditions must be respected. Never broaden effective access or suppress an existing mandatory restriction merely to implement the transition mechanism.

#### Semantic replacement and reconciliation

For each approved transitional permit, establish its reference effective permitted coverage T_i in the relevant scope, direction, time and semantic universe, retaining its original semantics and provenance. Let A denote comparable effective authorized coverage and D denote coverage explicitly excluded from the transition through controlled decisions. The residual is conceptually R_i = T_i minus (A union D). T_i must not be redefined as only the currently reachable part of an already shadowed rule: otherwise shadowing could be mistaken for successful authorization. Maintain a suitable reference and reassess changes, overlap and evidence comparability. D must not suppress independently justified effective access; conflicts require disposition. This is a conceptual comparison model, not an implementation algorithm.

| Replacement assessment | Candidate treatment |
|---|---|
| Not replaced | Preserve the valid transitional exception and continue review. |
| Partially replaced | Preserve remaining coverage; optionally prepare a semantically safe narrowing. |
| Fully replaced by authorized coverage | Propose retirement/removal of the obsolete transitional rule or exception after verifying the resulting configuration preserves required coverage and relevant controls. |
| Fully resolved by authorization and explicitly agreed exclusions | Propose retirement after verifying the authorized and excluded portions and the intended change. |
| Incomparable or uncertain | Expose the uncertainty; do not infer safe removal. Review exception validity and escalate if unresolved. |

An earlier transitional rule may shadow a later transitional rule; this does not establish replacement by authorized policy. Lack of hits, a lower hit count or fewer ACL lines is not proof of semantic replacement or a safe exit. Evaluate overlapping rules without double-counting coverage, including effects on other rules and controls. Withdrawal or expiry of a domain authorization must not silently restore permission via a transition exception; preserve other independently authorized coverage and handle the withdrawal explicitly.

Reconciliation retains two distinct assessments: conformity to required domain-authorized policy (including excess configured coverage), and whether departures are covered by valid approved transition exceptions. An exception is a reason for preserving specified technical coverage during an authorized transition, not domain authorization of every covered communication. The change-preparation consumer must distinguish uncovered discrepancies, protected transitional coverage and obsolete exceptions eligible for controlled removal. A valid exception is not a blanket ignore flag; changes to its scope or validity must be visible. Full replacement supports a removal proposal, not autonomous execution. Actual changes require applicable authority and independent read-back.

#### Completion and safety

The transition is complete in a declared scope when the residual transitional coverage has been eliminated, obsolete transition exceptions and their corresponding technical permits have been retired or removed, and independently acquired comparable evidence supports conformity to required policy. Obtain the authorized exit decision, including assessment of necessary services and residual uncertainty. Deliberate exclusion of remaining coverage is a risk-bearing decision, not evidence that the underlying communications were unnecessary.

Rare scheduled, disaster-recovery or emergency communications may be absent from observations. Zero hits cannot prove no remaining legitimate need or justify removal. Incorporate declared needs, owner review, risk acceptance and controlled change/rollback. The duration is determined by the responsible specialists; it is not a product-prescribed training period. Progress measures should distinguish known authorized coverage, unresolved transitional coverage, deliberate exclusions, incomparable coverage and technical retirement without implying guaranteed uninterrupted service or reachability.

#### CAP-10.05 — Transitional Policy Management (PROPOSED revision)

**Purpose:** enable accountable preservation, progressive replacement and retirement of explicitly accepted transitional permissions while bringing a defined enforcement scope under justified network access governance.

**Responsibility:** manage the identity, approved scope, justification of the exception itself, authority, validity, lifecycle and traceability of transitional permissions; expose their replacement and retirement status using existing semantic comparison and change-governance capabilities. Support governed bulk designation for existing configurations and an exit decision with independently verified retirement. The exception lifecycle is separate from the lifecycle of authorized domain communications.

**Inputs:** interpreted configured permission coverage, applicable enforcement context, approved exception decisions and constraints, required authorized coverage, source-qualified observation and reconciliation evidence.

**Outputs:** attributable transitional exception records and lifecycle state, approved preservation constraints for change preparation, unresolved or replaced coverage and candidates for narrowing/retirement, evidence-qualified onboarding progress and exit status.

**Contributing capabilities:** CAP-06.04 (configured policy interpretation), CAP-06.05 (communication set operations), CAP-07 (domain recognition and enrichment), CAP-04 (authority and access governance), CAP-05 (desired authorized policy), CAP-08 (analysis), CAP-09 (enforcement applicability), CAP-10 (policy reconciliation and controlled changes). These remain responsible for their existing concerns; the candidate does not duplicate their operations or introduce a second authorization policy.

**Placement:** CAP-10.05 under CAP-10 in the accompanying proposed map revision. The map is the canonical capability definition; this section explains its PG-12 rationale and candidate usage. A broader generic policy-exception mechanism is deferred until demonstrated additional demand.

#### Cross-contract alignment

Owner agreed on 2026-12-02 to prepare the scope extension and CAP-10.05 placement; final joint review and acceptance remain pending. The accompanying [Vision](vision.md) and [Capability Map](capability-map.md) changes address the gap identified at accepted baseline `0779c8cf513c39655fc21c13de76c7e0def61650`. NAPMS owns the lifecycle of scoped transitional exceptions; direct device execution is not required for initial useful delivery. CAP-10.01 assesses replacement and excess relative to required policy separately from exception disposition; CAP-10.03 consumes valid preservation constraints. Ordinary domain authorization obligations remain unchanged.

**P0 acceptance conditions:** preserve the resolved-subject and sufficient-justification invariant for ordinary domain authorizations; keep exception approval distinct from traffic authorization and change execution authority; compare comparable effective coverage and retain evidence of restrictions, order and scope; do not infer replacement from shadowing or missing observations; preserve independently authorized coverage and prevent withdrawal/expiry from falling through to a permissive exception.

**P1 follow-up questions:** appropriate authority and separation of duties for exception decisions, identity/versioning and bulk scope, review/expiry and safe treatment of stale exceptions, evidence requirements for retirement, and feasible rule attribution and representation on selected devices. These belong to subsequent domain, functional and requirements analysis, not a predetermined architecture. No OpenSpec change, automatic permissive startup, automatic authorization, autonomous opening/removal, physical rule-fragmentation requirement, observation period, device behavior or delivery priority is approved here.

## OS-03 — Distribute recognition and justification to knowledgeable participants

**Context and problem.** Technical evidence reveals communications that have not yet been explained or authorized. A central security team cannot reliably know every application deployment, dependency, business purpose or technical necessity. A resource's source-side and destination-side stewards may each hold different pieces of the answer.

**Actors.** Resource/deployment stewards for both ends, application-profile and business/technical need owners, central security analysts, catalogue reviewers and authorized decision makers.

**Operational narrative.** Select an unexplained communication or permission from OS-01/OS-02. Match it to known resources, addresses, roles, placements and profiles to the extent possible; retain alternatives and unresolved items. Identify appropriate responsible participants, assign or expose reviewable knowledge and access-related questions within their permitted visibility, and allow concurrent contributions. For example, the source steward explains why its component calls a service, while the destination steward identifies the service provided and applicable constraints. Complete or correct catalogue knowledge through authorized enrichment; resolve conflicting descriptions, identify the purpose and criticality where applicable, and distinguish necessary, unnecessary and still unknown coverage. An appropriately authorized actor prepares a request or disposition where relevant. A separate authorized decision establishes, changes or withdraws access. Track attributable contributions and unresolved responsibility.

**Expected outcome.** The organization can describe and justify connectivity in parallel at the sources of knowledge, reducing central manual effort. Security specialists focus on oversight, accountable decisions and unresolved risks instead of manually describing all flows.

**Alternatives and constraints.** Existing profile knowledge, technical service documentation or a single competent steward may be sufficient for some cases; mandatory bilateral approval of every flow is not assumed. Evidence, recognition, accepted knowledge and authorization are distinct. A participant may decline to confirm a proposed association without revoking a permission. Missing or conflicting responses remain visible; absence of a response is not a decision. Access to associated information is subject to scoped authority (OS-04).

**Open questions.** Assignment and escalation, collaboration granularity and sufficiency of evidence, conflict resolution, responsibility for shared services and exact decision authority.

**Traceability:** PG-01, PG-02, PG-03, PG-09, PG-11, PG-12; CAP-01.03, CAP-02, CAP-03, CAP-04, CAP-07, CAP-08, CAP-11.

## OS-04 — Manage connectivity for resources in one's authorized scope

**Context and problem.** A person responsible for infrastructure needs to understand its deployed components and access needs, without requiring global infrastructure visibility or central manual assistance. Resource responsibility and permission to edit are independent.

**Actors.** Resource owners, administrators, deployment and profile stewards, access requesters and decision makers. An individual may have different roles and grants for different resources.

**Operational narrative.** Enter a resource-centric workspace or equivalent authorized view. Discover resources within the user's visibility and distinguish those for which they are responsible, those they may edit, those with read-only information, and those they cannot see. Inspect resource identity, addresses/endpoints, application component roles and known placements; distinguish incoming and outgoing dependencies. Inspect applicable needs, requests and decisions, effective authorized access, required and configured permissions, observed traffic and discrepancies where authorized and evidenced. Update catalogue knowledge and describe placement only within applicable authority; create or refine a need or other documented justification and initiate an access request when permitted. Track its decision and known technical realization independently. An illustrative single resource can be read-only for its owner, editable for its administrator, and selectively readable by a remote requester who needs to identify the destination. The requester need not see unrelated interactions or confidential fields.

**Expected outcome.** Users can understand their relevant infrastructure, identify access gaps and initiate appropriate actions independently within their granted scope. Status is a coherent view of distinct facts, not one flattened access state.

**Alternatives and constraints.** A workspace is an operational concept, not a required UI screen; an API or another presentation can support the same outcome. Both incoming and outgoing dependencies matter; no source-only request model is imposed. Responsibility does not confer write or approval authority. Read access to a resource does not imply access to all its data or communications. Server-side action and data-scope enforcement remains necessary. Configured permission does not prove reachability; unknowns remain visible.

**Open questions.** Exact source/destination request authority, field/action scope, responsibility vs grants, catalogue change workflow and useful minimum presentation.

**Traceability:** PG-01, PG-02, PG-03, PG-11; CAP-01, CAP-02, CAP-03, CAP-04.01, CAP-04.02, CAP-04.03, CAP-05, CAP-07, CAP-08.01, CAP-10.

## OS-05 — Work with, compose and enrich communication sets independently of purpose

**Context and problem.** Operators often receive an unfamiliar ACL, observed traffic, a collection of reusable policy fragments or profiles, and manually described communications. They need to manipulate and reuse these fragments like a patchwork, without first knowing the complete business purpose or obtaining access authorization. Textual rule editing can introduce unintended coverage or lose provenance and context.

**Actors.** Network/security analysts and operators, communication-profile stewards and authorized consumers of connectivity information.

**Operational narrative.** Obtain source-qualified data and derive suitable semantic communication sets. Choose one or more sets, select subsets, combine, intersect, subtract, decompose, consolidate or eliminate overlap. Inspect an unfamiliar set, recognize available resources, application profiles, roles, interactions and business context, and attach attributable known associations without overwriting unresolved or distinct assertions. Compare the resulting set with relevant effective configured coverage to establish where and to what extent it is represented within known applicability. Independently reuse or export a suitable set; for example, compose a candidate policy from observed flows, selected existing fragments, profiles and manual additions. Deliberate coverage changes remain identifiable; optimizations preserve represented coverage and material distinctions. If the result is to become domain-authorized access, submit it through the ordinary governed process, and separately prepare authorized technical changes when appropriate.

**Expected outcome.** A conceptual communication-set workbench reduces manual effort in analysis, semantic transformation, enrichment and preparation of reusable communication descriptions or policy candidates.

**Alternatives and constraints.** Manipulation, enrichment and comparison are independent operations; no mandatory recognition step precedes every transformation or export. Ordered ACL permit/deny rules and other conditions require suitable interpretation before set algebra. Preserve source evidence, provenance, semantics and distinct assertion types; observations and configured permissions are not authorization. Export does not authorize execution. No physical ACL minimization, single screen or optimization algorithm is mandated.

**Open questions.** Supported semantic dimensions, representation limits, enrichment/provenance model, operation safety and attribution when fragments overlap.

**Traceability:** PG-04, PG-05, PG-09, PG-10; CAP-06.02, CAP-06.03, CAP-06.04, CAP-06.05, CAP-06.06, CAP-07, CAP-08, CAP-09, CAP-10.

## OS-06 — Explain a communication and assess consequences of its removal

**Context and problem.** An analyst or operator is asked what a particular flow or ACL permission is for and whether it can be disabled. Address/port knowledge alone cannot explain its purpose or operational criticality. For example, a communication may be necessary for a mail service; removing it could impair mail delivery, but actual impact depends on known dependencies and alternatives.

**Actors.** Network/security analysts, operators, resource and application stewards, business or technical need owners and authorized decision makers.

**Operational narrative.** Select an observed communication, configured permission, resource, process or other scoped subject. Trace known associations through resource identities, endpoints, roles, placements, directed interactions, needs or technical purposes, decisions, effective authorizations, required policy and configured evidence. Identify applicable business processes or infrastructure/technical purposes, continuing justification, attributed criticality, alternative bases and uncertainties. Investigate potential consequences of withdrawal for dependent services and processes. Conversely, select a process or technical service and retrieve its known communications and policy realization. Provide evidence-qualified findings to the decision maker; if withdrawal is approved, follow OS-07 and preserve coverage needed by other authorizations.

**Expected outcome.** An authorized user can explain what a communication supports, why it is permitted and the known consequences of changing it; unknown, ambiguous or incomplete conclusions remain visible.

**Alternatives and constraints.** Business context is required when applicable, not invented for technical access. A broad permission may support several distinct interactions and purposes. Do not equate criticality of an entire ACL row with a single flow or process. Do not infer end-to-end reachability or certain disruption from configuration alone; known evidence and dependency alternatives constrain conclusions.

**Open questions.** Criticality attribution/aggregation, evidence sufficient for impact assessment and treatment of shared dependencies.

**Traceability:** PG-03, PG-05, PG-06, PG-08, PG-09; CAP-01, CAP-02, CAP-03, CAP-04, CAP-05, CAP-06, CAP-07, CAP-08.01, CAP-08.02, CAP-09, CAP-10, CAP-11.

## OS-07 — Continuously maintain justified access and policy conformity

**Context and problem.** The long-term ideal is a comprehensively controlled, explainable network in which all necessary authorized communications are supported and unnecessary or unjustified access is excluded. In a hypothetical stable infrastructure this target is easier to define, but in real operations resources, deployments, needs, addresses and configurations change; the target continually moves.

**Actors.** Resource/application/need stewards, access requesters, authorized decision makers, network policy operators and security analysts.

**Operational narrative.** Maintain connectivity-relevant resource and application knowledge, requirements for communications and responsibility. A new or changed need originates from business, infrastructure or other technical purpose; prepare a request, establish resolved participants and sufficient documented justification and obtain an authorized decision. Maintain effective authorizations independently of actual configuration, generate required policy and determine applicable enforcement locations from known evidence. Compare with fresh comparable configured coverage, identify matching, missing, excess or incomparable cases and separately retain valid transitional exceptions during ongoing onboarding. Investigate discrepancies, authorize disposition and prepare targeted changes; apply through permitted direct or external execution and independently reassess using fresh evidence. When needs change, expire or end, assess all continuing valid bases, decide on modification or withdrawal and preserve coverage still needed independently. Maintain history of decisions, evidence and outcomes; repeat as the infrastructure changes.

**Expected outcome.** Continually approach and maintain the North Star in declared managed scopes: justified authorized access, known purpose/criticality where applicable and verified policy conformity, with visible uncertainty and accountable decisions.

**Alternatives and constraints.** An authorized communication requires sufficient documented basis; business, infrastructure and technical purposes are legitimate, duration is separate. Unknown configured access is a review candidate rather than automatically authorized or deleted. Rejecting a new request is not revocation or technical denial. Default-deny behavior and actual blocking depend on comprehensive correctly configured external enforcement, not NAPMS alone. No independent reachability calculation, route/path discovery or active testing is implied. No guarantee that the entire network is described or all rare flows observed.

**Open questions.** Source freshness and review cadence, appropriate delivery scope, policy applicability and operational acceptance criteria.

**Traceability:** North Star, PG-01–PG-12 as applicable, particularly PG-03, PG-06, PG-07, PG-08, PG-09; CAP-01–CAP-11 as applicable, particularly CAP-04, CAP-05, CAP-08, CAP-09, CAP-10, CAP-11.

## Basis and follow-up

- Owner's product discussions on 2026-12-02: network ideal, technical and business justification, communication-set manipulation, resource-scoped views, distributed recognition and hard/soft onboarding; recorded as proposed target narratives in [PR #189](https://github.com/lehater/napms-2/pull/189).
- [Product Vision](vision.md), [Product Goals](goals.md) and [Capability Map](capability-map.md): scope, outcomes and abilities remain the canonical respective artifacts.
- [Historical user journeys](../research/user-journeys.md): supplementary research only. Do not treat historical identifiers or NAPMS-1 implementation as accepted NAPMS-2 obligations.

For a selected increment, derive only the relevant Use Cases, functional/domain models, system requirements and validation evidence. Preserve links to these scenario IDs; do not create an additional workflow, release gate or duplicate requirements catalogue.

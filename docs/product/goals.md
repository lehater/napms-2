# NAPMS-2 — Product Goals

**Status:** PROPOSED — candidate goals for owner review; no delivery priority, quantitative target or implementation commitment is approved by this document.

## Purpose

Define the desired user and organizational outcomes that guide target-state selection, gap analysis, the Product Roadmap and validation of delivered value.

Inputs: [Product Vision](vision.md), including agreed scope and stakeholder needs, and the [Capability Map](capability-map.md). The map describes target abilities; goals explain why achieving selected outcomes matters. Multiple capabilities may contribute to a goal, and a capability may support multiple goals. Assessment evidence and user needs inform selection and prioritization. This document neither changes the agreed scope nor declares current capability coverage.

## Long-term target outcome (North Star)

Achieve and continuously maintain, within a declared managed scope, a state in which all necessary authorized communications are supported by the required network policy, only sufficiently justified communications are permitted in the target state, configured policy conforms to required policy, and the participants, purpose, authorization basis and applicable criticality of the communications are explainable.

The idealized stable-infrastructure scenario makes the target easier to describe. Real infrastructure, needs, evidence and authorizations change continuously; progress therefore means reducing unexplained permissions, unnecessary coverage and material discrepancies while preserving necessary services. A frozen topology does not imply stable needs or complete evidence.

Actual blocking of unauthorized traffic depends on comprehensive and correctly operating external enforcement and the absence of bypasses. NAPMS-2 supports governance, required policy generation and evidence-qualified conformity assessment; it does not independently prove end-to-end reachability or guarantee universal enforcement. Criticality and impact conclusions are limited to known dependencies and evidence.

## PG-09 — Explainable purpose, justification and business criticality of network communications

**Desired outcome:** authorized users can determine why a network communication is needed, what business processes or technical purposes it supports, how critical its disruption would be where assessable, and on what basis it is permitted. Starting from a configured access permission, users can trace its known communication coverage to applicable domain interactions, authorizations and their justification; starting from a process or technical need, users can identify the relevant communications and their known policy realization.

**Value:** make network access understandable in terms of organizational purpose and operational consequences, rather than only addresses, protocols and ports. Support accountable review of access and better-informed changes, including identification of permissions whose justification or criticality remains unknown. Starting with an unfamiliar ACL, observed communication or supplied communication set, identify possible associations with resources, application profiles, roles, deployments, interactions and applicable process context. Enrich those associations with attributable evidence and expose unresolved or multiple interpretations; recognition alone establishes neither justification nor authorization.

**Beneficiaries:** business process or need owners, resource and communication-profile stewards, access decision makers, network policy operators and network/security analysts.

**Scope and assumptions:**

- The owner's target scenario assumes that relevant traffic is subject to access-list or equivalent network policy enforcement. The organization must establish the actual managed scope, enforcement coverage and evidence completeness. This is a scenario assumption, not a guarantee of universal control by NAPMS-2.
- A configured ACL rule, its effective permitted communication coverage, observed traffic, domain interaction, declared need and authorized access are distinct facts. An ACL entry alone cannot establish business purpose, criticality, authorization, actual traffic or end-to-end reachability.
- One rule or technical communication may cover multiple domain interactions and independent justifications; one interaction may correspond to multiple permissions or enforcement points. Trace associations at the semantic coverage level where evidence permits; retain relevant multiple, partial, conflicting and unresolved associations.
- Preserve business-process dependencies and their criticality where applicable. Infrastructure or operational communications may have a legitimate technical justification without an artificial business process. Do not equate missing business context with low criticality or unjustified access.
- Assess criticality as a property of the consequences of disrupting relevant interactions and dependent processes or technical services, with attribution and explicit uncertainty. Do not assume a universal aggregation formula or assign one criticality to an entire ACL row without evidence.
- The long-term ambition is explainability of all relevant communications within a declared managed scope. Unknown or incomparable portions must remain visible, rather than be silently counted as explained. No independent reachability calculation, ordered traffic path discovery or active testing is implied.

### Illustrative traceability

Business process / technical purpose ↔ connectivity need or other documented justification ↔ directed application or infrastructure interaction ↔ authorized access ↔ required policy ↔ effective configured permission coverage.

These are conceptual associations, not mandatory database relations or a one-to-one chain. Observed traffic and external test results provide separate evidence. Business context is optional in the target Vision where it is not the basis for access; current accepted OpenSpec obligations remain effective until explicitly changed.

### Candidate success measures

Assess within a declared scope and time, using evidence of known quality and coverage. Select units of measurement, denominators, baseline, thresholds and acceptable uncertainty with the owner before using these measures for commitments. Do not count ACL rows, overlapping ranges or hypothetical packets as interchangeable units.

| Measure | What it evaluates |
|---|---|
| Purpose explainability | Proportion of assessed communications or semantic permission coverage with identifiable, evidence-supported business or technical purpose. |
| Business-context coverage | Proportion of communications for which business context is applicable that are associated with their known process or need; distinguish not applicable from unknown applicability. |
| Justification coverage | Proportion of assessed configured permission coverage traceable to documented effective authorization and its basis; separate partial, missing and incomparable coverage. |
| Criticality explainability | Proportion of relevant communications for which disruption consequences and attributed criticality can be established; report unknown or conflicting assessments. |
| Bidirectional traceability | Ability to retrieve known communications and policy coverage from a selected process or technical purpose, and known purposes, justification and criticality from selected permission coverage, with provenance and visible gaps. |

Qualitative validation: an authorized analyst can investigate a selected permitted communication and explain its known purpose, authorization and disruption consequences from available evidence; ambiguous or missing associations are disclosed. A process owner can identify the known communications on which the selected process depends. No numeric target, baseline or complete coverage claim is established yet.

### Capability contribution

Core: CAP-03 (Business Connectivity), CAP-08 (Connectivity Analysis), CAP-07 (Domain Recognition and Enrichment). Supporting: CAP-01 and CAP-02 (identities, interaction and deployment knowledge), CAP-04 and CAP-05 (governance and desired policy), CAP-06 (technical evidence and effective configured coverage), CAP-09 and CAP-10 (applicability and policy reconciliation), CAP-11 (accountability and reporting). These are contribution relationships, not a commitment to implement all associated capabilities in one increment.

## PG-10 — Connectivity information manipulation and reuse

**Desired outcome:** reduce the effort required to investigate, transform, enrich, compose and reuse network communication sets regardless of their origin or known business purpose, while retaining semantic coverage, evidence, provenance and material distinctions.

**Value:** a user can work on unfamiliar access lists, observed traffic, existing policy fragments, profiles or manually supplied sets without first completing domain recognition. Suitable sets can be selected, combined, intersected, subtracted, decomposed and consolidated, enriched with available domain knowledge, compared with relevant effective configured coverage and exported. This is a conceptual communication-set workbench, not a commitment to a specific screen or component.

Semantics-preserving transformations must retain represented coverage and relevant distinct annotations; deliberate changes must be identifiable. Ordered permit/deny rules and other conditions require suitable semantic interpretation before applicable set operations. Distinguish observed, configured, proposed and authorized assertions. Preparing a project policy from observed traffic or composed fragments does not authorize it. Export authority is separate from execution authority.

**Candidate success evidence:** comparable preparation and investigation tasks require less manual effort; suitable set operations preserve expected coverage and provenance, and resulting sets can be reused or exported with explicit limitations.

**Contributing capabilities:** CAP-06, especially CAP-06.02, CAP-06.04, CAP-06.05 and CAP-06.06; CAP-07, CAP-08 and CAP-10 where applicable. PG-09 concerns what users can understand; PG-10 concerns the effectiveness of information manipulation and reuse.

## PG-11 — Resource-centric connectivity awareness and management

**Desired outcome:** responsible and otherwise authorized users have an understandable, resource-centric view of their relevant infrastructure, its network dependencies and access state, and can independently perform permitted catalogue and access-request actions.

Users can inspect relevant resources, endpoints and addresses, application roles and placements, incoming and outgoing dependencies, needs, requests and decisions, effective authorized access, required and configured policy and observed evidence where available. Unknown, incomplete and discrepant states remain distinct; configured permission is not proof of reachability. Users can maintain the knowledge they are authorized to edit, articulate needs and initiate and track access requests.

Responsibility, visibility and action authority are independent. The same resource may be read-only for a responsible owner, editable for an administrator and selectively visible to another requester. Access to resource identity need not grant visibility of all associated information or interactions. Resource ownership does not confer authority to approve traffic. Source-side and destination-side responsibilities may both be relevant; exact request ownership, actor grants and field/action scopes require later domain and requirements analysis. A workspace or personal dashboard is an illustrative user concept, not a prescribed UI architecture.

**Candidate success evidence:** an authorized resource steward can retrieve a coherent view and carry out permitted updates and requests without central manual assistance; representative access-control cases prevent unauthorized reading, changes or approvals.

**Contributing capabilities:** CAP-01, CAP-02, CAP-03, CAP-04, CAP-05, CAP-07, CAP-08 and CAP-10.

## PG-12 — Distributed connectivity governance and safe onboarding

**Desired outcome:** reduce the time, central manual effort and disruption risk involved in bringing existing or initially unknown network communications under justified governance, by involving the people with relevant resource, application and process knowledge and enabling an evidence-informed, controlled transition toward the long-term target.

When NAPMS-2 starts with an empty domain authorization policy, existing configured permissions and observed communications may remain legitimate, unknown, excessive or unsupported by evidence. Acquire and interpret available technical data, recognize known domain participants, identify responsible persons and distribute reviewable knowledge and access-related questions to appropriate participants. Source and destination stewards can contribute complementary context concurrently where applicable; universal bilateral approval is not assumed. Recognition, knowledge acceptance, sufficient justification, authorized access decisions and technical changes remain distinct. Unknown permissions are review candidates, not automatically authorized or safe to remove. Central security staff can focus on oversight and decisions rather than describing every resource and interaction.

**Candidate success evidence:** increased attributable ownership and purpose coverage, lower central manual effort per reviewed communication, reduced unresolved configured coverage and fewer disruption incidents attributable to onboarding changes. Measure within declared scope, with evidence of uncertainty and without rewarding unsafe bulk approval or closure.

**Contributing capabilities:** CAP-01, CAP-02, CAP-03, CAP-04, CAP-05, CAP-06, CAP-07, CAP-08, CAP-09, CAP-10 and CAP-11 as applicable.

### Onboarding strategy candidates — open product-scope question

Two transition strategies serve PG-12. They are candidate scenarios, not approved requirements or an amendment to the accepted Vision.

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

#### Candidate capability — Transitional Policy Management (PROPOSED)

**Purpose:** enable accountable preservation, progressive replacement and retirement of explicitly accepted transitional permissions while bringing a defined enforcement scope under justified network access governance.

**Responsibility:** manage the identity, approved scope, justification of the exception itself, authority, validity, lifecycle and traceability of transitional permissions; expose their replacement and retirement status using existing semantic comparison and change-governance capabilities. Support governed bulk designation for existing configurations and an exit decision with independently verified retirement. The exception lifecycle is separate from the lifecycle of authorized domain communications.

**Inputs:** interpreted configured permission coverage, applicable enforcement context, approved exception decisions and constraints, required authorized coverage, source-qualified observation and reconciliation evidence.

**Outputs:** attributable transitional exception records and lifecycle state, approved preservation constraints for change preparation, unresolved or replaced coverage and candidates for narrowing/retirement, evidence-qualified onboarding progress and exit status.

**Contributing capabilities:** CAP-06.04 (configured policy interpretation), CAP-06.05 (communication set operations), CAP-07 (domain recognition and enrichment), CAP-04 (authority and access governance), CAP-05 (desired authorized policy), CAP-08 (analysis), CAP-09 (enforcement applicability), CAP-10 (policy reconciliation and controlled changes). These remain responsible for their existing concerns; the candidate does not duplicate their operations or introduce a second authorization policy.

**Proposed placement:** a child of CAP-10 is a candidate placement, subject to inter-capability review. No permanent capability identifier or map amendment is assigned. A broader generic policy-exception mechanism may be considered later only if demonstrated additional use cases warrant it.

#### Cross-contract alignment — proposed scope decision

Review against accepted Vision and Capability Map at `0779c8cf513c39655fc21c13de76c7e0def61650` identifies a target-scope gap, not an implementation deficiency. PG-12 expresses the value; the existing map provides semantic operations, recognition, authority, required policy generation, comparison and controlled technical changes, but does not own the lifecycle of approved transitional preservation constraints.

**Recommended decision (owner approval pending):** include governance of scoped transitional exceptions in the target product. NAPMS maintains attributable decisions and lifecycle state, distinguishes valid preservation constraints from unresolved or expired exceptions, and supports controlled retirement. Direct device execution is not a prerequisite: changes may be prepared for an external operator under existing capabilities. Reject an observation-only target as insufficient for the discussed workflow, although observation and advisory output may be a useful initial delivery slice.

**Proposed Vision addition:** within policy reconciliation and change management, support accountable onboarding of existing or newly installed enforcement configurations by governing explicitly approved, scoped temporary preservation of configured permissions, assessing progressive replacement by justified authorized coverage and preparing controlled retirement. Keep transitional exceptions separate from domain-authorized access; retain visible excess coverage, authority, validity, provenance and uncertainty. Do not automatically grant or remove network access.

**Proposed Capability Map delta (not yet applied):**

- Extend CAP-10 parent responsibility to include governed transition exceptions.
- Candidate child `CAP-10.05` (provisional identifier only), **Transitional Policy Management**: govern the accountable lifecycle of explicitly accepted, scoped transitional configured permissions, including individual or bulk designation, validity and preservation constraints, assessment of replacement by authorized coverage or controlled exclusion, and retirement with attributable evidence and unresolved conditions.
- Clarify CAP-10.01 output: distinguish excess relative to required authorized policy from the disposition of that excess under valid transitional exceptions; preserve incomparable cases. A transition exception never changes the required authorized policy.
- Clarify CAP-10.03 preconditions: respect valid scoped preservation constraints; propose safe replacement or retirement where supported, without widening coverage, suppressing mandatory restrictions or silently restoring withdrawn authorization. Expired, altered or ambiguous exceptions require explicit disposition, not automatic continued acceptance or automatic deletion.
- CAP-04.01/.02 provide scoped authority and admission; CAP-10.05 owns exception decisions and history, not CAP-04.04 domain access decisions. CAP-05 remains the source of authorized and required policy; CAP-06.04/.05 provide semantic interpretation and set operations; CAP-10.02/.04 retain discrepancy review and authorized execution. No new top-level capability, generalized exception framework, or changes to domain authorization requirements are proposed.

**P0 acceptance conditions:** preserve the resolved-subject and sufficient-justification invariant for ordinary domain authorizations; keep exception approval distinct from traffic authorization and change execution authority; compare comparable effective coverage and retain evidence of restrictions, order and scope; do not infer replacement from shadowing or missing observations; preserve independently authorized coverage and prevent withdrawal/expiry from falling through to a permissive exception.

**P1 follow-up questions:** appropriate authority and separation of duties for exception decisions, identity/versioning and bulk scope, review/expiry and safe treatment of stale exceptions, evidence requirements for retirement, and feasible rule attribution and representation on selected devices. These belong to subsequent domain, functional and requirements analysis, not a predetermined architecture.

**Open decision:** approve or reject the proposed expansion of target scope and CAP-10 placement before changing accepted Vision or Capability Map. No permanent ID, OpenSpec change, automatic permissive startup, automatic authorization, autonomous opening/removal, physical rule-fragmentation requirement, observation period, device behavior or delivery priority is approved here.

## Other candidate goals

The following are initial hypotheses derived from the accepted Vision and Capability Map. They require owner validation, prioritization and appropriate success criteria. IDs are provisional discussion references; order is not priority. PG-09 through PG-12 and the long-term target are elaborated above because the owner raised them explicitly, not because their delivery priority is established.

| ID | Desired outcome | Candidate evidence of value | Contributing capabilities |
|---|---|---|---|
| PG-01 | Improve reliability and currency of resource and application communication knowledge. | Known catalogue gaps, conflicts and stale information decrease in a defined scope. | CAP-01, CAP-02, CAP-07 |
| PG-02 | Reduce effort and elapsed time to establish justified network access. | Comparable request journeys require less manual effort and time without weakening authorization or justification. | CAP-03, CAP-04, CAP-05 |
| PG-03 | Ensure justified network access throughout the authorization lifecycle; reduce the risk of retaining access whose basis is unknown, insufficient or no longer valid. | Every granted authorization has a resolved subject, sufficient documented business, infrastructure or other technical justification and an authorized decision. Access requiring review is identifiable; authorized withdrawals are reflected in required policy and configured-policy conformity can be reassessed separately. | CAP-03, CAP-04, CAP-05, CAP-10 |
| PG-04 | Reduce effort to obtain and process connectivity-relevant technical information. | Comparable evidence intake, normalization and recognition work requires less manual handling while retaining provenance and limitations. | CAP-06, CAP-07 |
| PG-05 | Reduce effort and time to investigate known network communications and access questions. | Analysts obtain an evidence-qualified explanation more efficiently; no claim of independent reachability determination. | CAP-06, CAP-07, CAP-08 |
| PG-06 | Reduce the risk of disrupting dependent business or technical services during infrastructure and network policy changes. | Affected dependencies and uncertainties are identified before a change; subsequent outcomes are assessed where evidence permits. | CAP-01, CAP-03, CAP-08, CAP-09, CAP-10 |
| PG-07 | Reduce confirmed discrepancies between required and configured network policy in managed scope. | Comparable missing or excess semantic permission coverage is reduced; incomparable cases remain distinct. | CAP-05, CAP-06, CAP-09, CAP-10 |
| PG-08 | Improve transparency and accountability of access management decisions and actions. | Authorized users can retrieve attributable decision, change and justification history within available evidence. | CAP-04, CAP-05, CAP-08, CAP-11 |

PG-03 expresses an existing fundamental authorization invariant: no new domain authorization without sufficient documented justification and an authorized decision; the ideal target is every effective authorization having a continuing valid basis. This is distinct from observed or configured unknown access. Business context is required when applicable, not an artificial prerequisite for every infrastructure or technical need. The exact justification taxonomy and continued-validity evaluation belong to later analysis; duration is a separate dimension.

PG-09 concerns explainability of communications and their business/technical significance; PG-01 concerns underlying knowledge quality, PG-05 investigation efficiency and PG-08 accountability. PG-10 concerns manipulation and reuse rather than mere data acquisition (PG-04). PG-11 concerns individual resource-scoped awareness and agency; PG-12 concerns distributed organizational onboarding and safe transition. Review these overlaps when selecting goals; combine candidates only if their intended outcomes and consumers justify it.

## Use in product planning

1. Confirm the beneficiary, problem, desired outcome, relevant scope and evidence of value for selected goals.
2. Use goals and the Capability Map with evidence-based AS-IS assessment to select a bounded Target State. Identify gaps material to that outcome and plan a useful increment in the [Product Roadmap](roadmap.md).
3. Validate the delivered increment against the selected outcome and its agreed success criteria. Refine goals as actual feedback becomes available.

Do not require detailed goals or metrics for every capability before delivering useful increments. No goal is yet selected as the next delivery objective by this document. The CAP-05 assessment pilot remains a separate proposal.

## Basis

- Accepted [Product Vision and Capability Map, PR #185](https://github.com/lehater/napms-2/pull/185).
- [Hierarchical capability identifiers, PR #187](https://github.com/lehater/napms-2/pull/187).
- [Engineering Profile, PR #183](https://github.com/lehater/napms-2/pull/183).
- Owner discussion of goal candidates, communication explainability and manipulation, resource-scoped responsibility and authority, justified access, the long-term ideal, and distributed onboarding. The hard/soft transition scenarios and broad temporary exception boundary are explicitly unresolved scope questions. Detailed formulations and measures remain proposals for review, not final owner acceptance.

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

Two transition strategies were raised by the owner. They are candidate scenarios serving PG-12, not approved requirements or an amendment to the accepted Vision.

- **Hard transition:** collect and interpret evidence, obtain domain knowledge and authorize necessary communications before a planned change to strict enforcement in a selected scope. Observation duration alone cannot establish completeness. Use profiles, owner declarations, known schedules, contingency needs and existing policy evidence as applicable; plan and authorize cutover, rollback and operational safeguards.
- **Soft transition:** preserve an explicitly agreed, bounded temporary transition envelope while gradually introducing justified authorized communications and deliberately excluding reviewed unnecessary or unacceptable coverage. Prefer preserving existing effective permitted coverage during onboarding; neither an empty NAPMS authorization policy nor enabling NAPMS implies changing existing enforcement or opening any-to-any access. In an otherwise permissive environment an initially broad transitional envelope may be considered only under an explicit risk-acceptance decision by the responsible authority, with scope, justification for the exception, ownership, review and expiration or exit conditions. Existing deny rules and unrelated safeguards must remain effective.

Conceptually, for one comparable enforcement scope, direction, time and semantic universe, let T0 denote the approved initial transition envelope, A the effective authorized coverage, and D the coverage explicitly removed from the transition envelope through controlled decisions. The residual transition coverage is R = T0 minus (A union D). The ideal exit is empty residual transition coverage, with confirmed technical removal of the transition exception and independently reassessed policy conformity. This is a simplified set model, not an algorithm for device rules: ordered rule actions, enforcement applicability, overlapping authorizations and actual representation constraints require later analysis. D must not suppress independently justified effective access; conflicts require disposition.

The residual is a separately attributable **transition exception**, not domain-authorized communication coverage. Its operational risk acceptance does not supply the missing purpose or approval of each covered communication. Collect source-qualified evidence of communications relying on the residual exception where available, without conflating rule counters, observed flows and semantic permission coverage. Physical fragmentation of an ACL is not a goal: a provider-specific fallback representation or explicit set subtraction may preserve the required semantics; choose only after evidence and feasibility assessment. If an authorization is withdrawn or expires, its coverage must not silently return to transitional permission; preserve other independently authorized coverage and handle the withdrawal explicitly.

Rare scheduled, disaster-recovery or emergency communications may be absent from observations. Zero hits on a transitional rule cannot prove no remaining legitimate need or justify removal. Incorporate declared and documented needs, owner review, risk acceptance and controlled change/rollback; retain explicit unknowns. Exit criteria include removal of residual permission coverage, assessment of known necessary access and outstanding risk, independent comparable evidence, and an authorized decision. Do not equate shrinking rule count with shrinking coverage or guaranteed uninterrupted service.

**Open decision:** the accepted Vision requires a resolved domain subject and sufficient justification for granted access; a broad temporary exception with unresolved subjects may not fit that contract. Determine whether NAPMS only observes and analyzes externally managed transition exceptions, or additionally owns a separately governed temporary exception lifecycle and its technical realization. The latter requires explicit owner agreement on product scope, authority, risk and separation from authorized policy, followed by Vision/Capability Map and specification review. Existing CAP-06.05 set manipulation, CAP-04 governance, CAP-05 policy, CAP-08 analysis and CAP-10 reconciliation offer relevant building blocks but do not by themselves establish an accepted transition-exception capability. No automatic permissive startup, automatic authorization, autonomous opening or removal, rule-fragmentation algorithm, observation period or device behavior is approved here.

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

# NAPMS-2 — Product Goals

**Status:** PROPOSED — candidate goals for owner review; no delivery priority, quantitative target or implementation commitment is approved by this document.

The capability references below are aligned with the owner-confirmed target scope. Goals and candidate measures retain their PROPOSED status. The owner has separately accepted the integrated Domain-assisted Workbench as the next product-design direction; this does not accept every goal, measure or delivery priority in this document. See the [Product Roadmap](roadmap.md).

## Purpose

Define the desired user and organizational outcomes that guide target-state selection, gap analysis, the Product Roadmap and validation of delivered value.

Inputs: [Product Vision](vision.md), including stakeholder needs and the target scope revision proposed in this PR, and the [Capability Map](capability-map.md). The map describes target abilities; goals explain why achieving selected outcomes matters. Multiple capabilities may contribute to a goal, and a capability may support multiple goals. [Operational Scenarios](operational-scenarios.md) preserve the context and rationale for these outcomes. User needs and relevant evidence inform selection and prioritization; existing implementation may be inventoried when useful. This document states candidate outcomes; scope changes are recorded in the accompanying Vision and Capability Map revision, and current capability coverage is not asserted.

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

Core: CAP-03 (Connectivity Needs and Justification), CAP-08 (Connectivity Analysis), CAP-07 (Connectivity Recognition and Enrichment). Supporting: CAP-01 and CAP-02 (identities, interaction and deployment knowledge), CAP-04 and CAP-05 (governance and desired policy), CAP-06 (technical evidence and effective configured coverage), CAP-09 and CAP-12 (applicability and semantic comparison), CAP-11 and CAP-13 (activity audit and authority). These are contribution relationships, not a commitment to implement all associated capabilities in one increment. See [OS-06](operational-scenarios.md#os-06--explain-a-communication-and-assess-consequences-of-its-removal).

## PG-10 — Connectivity information manipulation and reuse

**Desired outcome:** reduce the effort required to investigate, transform, enrich, compose and reuse network communication sets regardless of their origin or known business purpose, while retaining semantic coverage, evidence, provenance and material distinctions.

**Value:** a user can work on unfamiliar access lists, observed traffic, existing policy fragments, profiles or manually supplied sets without first completing domain recognition. Suitable sets can be selected, combined, intersected, subtracted, decomposed and consolidated, enriched with available domain knowledge, compared with relevant effective configured coverage and exported. This is a conceptual communication-set workbench, not a commitment to a specific screen or component.

Semantics-preserving transformations must retain represented coverage and relevant distinct annotations; deliberate changes must be identifiable. Ordered permit/deny rules and other conditions require suitable semantic interpretation before applicable set operations. Distinguish observed, configured, proposed and authorized assertions. Preparing a project policy from observed traffic or composed fragments does not authorize it. Export authority is separate from execution authority.

**Candidate success evidence:** comparable preparation and investigation tasks require less manual effort; suitable set operations preserve expected coverage and provenance, and resulting sets can be reused or exported with explicit limitations.

**Contributing capabilities:** CAP-06, CAP-12; CAP-07, CAP-08 and CAP-09 where applicable. PG-09 concerns what users can understand; PG-10 concerns the effectiveness of information manipulation and reuse. See [OS-05](operational-scenarios.md#os-05--work-with-compose-and-enrich-communication-sets-independently-of-purpose).

### Domain-assisted Workbench alignment (PG-10; owner-confirmed direction)

The prioritized bounded product outcome extends the independently modeled set workbench with available domain recognition and selection, without making domain knowledge a prerequisite for mathematical operations. Candidate actor outcomes, to be tested before detailed UC/F/DM elaboration, are: inspect known and unknown associations of selected communication coverage; distinguish complete, partial, multiple/conflicting and unresolved matches; select an exact domain-relevant subset with explicit handling of unmatched/ambiguous portions; propose or contribute missing knowledge within applicable authority; and reuse the resulting set through existing operations.

The accepted **direction** is not acceptance of these candidate actor goals as detailed use cases, a universal knowledge-contribution mechanism, full catalogue population or a requirement to perform PG-09's comprehensive authorization/criticality explanation. Recognition and association evidence do not authorize communications or change coverage implicitly. Relevant CAP-07 and CAP-01/02 responsibilities contribute to PG-10; CAP-05/08/09 are included only where a concrete selected goal requires them. Effectiveness and knowledge-feedback benefits remain unmeasured hypotheses.

## PG-11 — Resource-centric connectivity awareness and management

**Desired outcome:** responsible and otherwise authorized users have an understandable, resource-centric view of their relevant infrastructure, its network dependencies and access state, and can independently perform permitted catalogue and access-request actions.

Users can inspect relevant resources, endpoints and addresses, application roles and placements, incoming and outgoing dependencies, needs, requests and decisions, effective authorized access, required and configured policy and observed evidence where available. Unknown, incomplete and discrepant states remain distinct; configured permission is not proof of reachability. Users can maintain the knowledge they are authorized to edit, articulate needs and initiate and track access requests.

Responsibility, visibility and action authority are independent. The same resource may be read-only for a responsible owner, editable for an administrator and selectively visible to another requester. Access to resource identity need not grant visibility of all associated information or interactions. Resource ownership does not confer authority to approve traffic. Source-side and destination-side responsibilities may both be relevant; exact request ownership, actor grants and field/action scopes require later domain and requirements analysis. A workspace or personal dashboard is an illustrative user concept, not a prescribed UI architecture.

**Candidate success evidence:** an authorized resource steward can retrieve a coherent view and carry out permitted updates and requests without central manual assistance; representative access-control cases prevent unauthorized reading, changes or approvals.

**Contributing capabilities:** CAP-01, CAP-02, CAP-03, CAP-04, CAP-05, CAP-07, CAP-08, CAP-12 and CAP-13. See [OS-04](operational-scenarios.md#os-04--manage-connectivity-for-resources-in-ones-authorized-scope).

## PG-12 — Distributed connectivity governance and safe onboarding

**Desired outcome:** reduce the time, central manual effort and disruption risk involved in bringing existing or initially unknown network communications under justified governance, by involving the people with relevant resource, application and process knowledge and enabling an evidence-informed, controlled transition toward the long-term target.

When NAPMS-2 starts with an empty domain authorization policy, existing configured permissions and observed communications may remain legitimate, unknown, excessive or unsupported by evidence. Acquire and interpret available technical data, recognize known domain participants, identify responsible persons and distribute reviewable knowledge and access-related questions to appropriate participants. Source and destination stewards can contribute complementary context concurrently where applicable; universal bilateral approval is not assumed. Recognition, knowledge acceptance, sufficient justification, authorized access decisions and technical changes remain distinct. Unknown permissions are review candidates, not automatically authorized or safe to remove. Central security staff can focus on oversight and decisions rather than describing every resource and interaction.

**Candidate success evidence:** increased attributable ownership and purpose coverage, lower central manual effort per reviewed communication, reduced unresolved configured coverage and fewer disruption incidents attributable to onboarding changes. Measure within declared scope, with evidence of uncertainty and without rewarding unsafe bulk approval or closure.

**Contributing capabilities:** CAP-01–CAP-09 and CAP-11–CAP-13 as applicable.

### Operational scenarios

PG-12 is elaborated in [OS-01 — Onboard an existing infrastructure](operational-scenarios.md#os-01--onboard-an-existing-infrastructure-with-unknown-connectivity), [OS-02 — Transition from legacy or fallback permissions](operational-scenarios.md#os-02--transition-from-legacy-or-fallback-permissions-to-justified-enforcement) and [OS-03 — Distributed recognition and justification](operational-scenarios.md#os-03--distribute-recognition-and-justification-to-knowledgeable-participants). Both planned hard cutover and gradual replacement are external operational scenarios. Retain migration source and derived sets with context; authorization changes use approved requests only. OS-02 describes the current scope; independent exception lifecycle and concrete device changes are not current target capabilities. No implementation or delivery priority is selected.

## Other candidate goals

The following are initial hypotheses derived from the accepted Vision and Capability Map. They require owner validation, prioritization and appropriate success criteria. IDs are provisional discussion references; order is not priority. PG-09 through PG-12 and the long-term target are elaborated above because the owner raised them explicitly, not because their delivery priority is established.

| ID | Desired outcome | Candidate evidence of value | Contributing capabilities |
|---|---|---|---|
| PG-01 | Improve reliability and currency of resource and application communication knowledge. | Known catalogue gaps, conflicts and stale information decrease in a defined scope. | CAP-01, CAP-02, CAP-07 |
| PG-02 | Reduce effort and elapsed time to establish justified network access. | Comparable request journeys require less manual effort and time without weakening authorization or justification. | CAP-03, CAP-04, CAP-05 |
| PG-03 | Ensure justified network access throughout the authorization lifecycle; reduce the risk of retaining access whose basis is unknown, insufficient or no longer valid. | Every granted authorization has a resolved subject, sufficient documented business, infrastructure or other technical justification and an authorized decision. Access requiring review is identifiable; loss of relevance is visible for review without automatic revocation; approved withdrawals are reflected in required policy, and configured-policy conformity can be reassessed separately. | CAP-03, CAP-04, CAP-05, CAP-08, CAP-12 |
| PG-04 | Reduce effort to obtain and process connectivity-relevant technical information. | Comparable evidence intake, normalization and recognition work requires less manual handling while retaining provenance and limitations. | CAP-06, CAP-07 |
| PG-05 | Reduce effort and time to investigate known network communications and access questions. | Analysts obtain an evidence-qualified explanation more efficiently; no claim of independent reachability determination. | CAP-06, CAP-07, CAP-08 |
| PG-06 | Reduce the risk of disrupting dependent business or technical services during infrastructure and network policy changes. | Affected dependencies and uncertainties are identified before a change; subsequent outcomes are assessed where evidence permits. | CAP-01, CAP-03, CAP-08, CAP-09, CAP-12 |
| PG-07 | Reduce confirmed discrepancies between required and configured network policy in managed scope. | Comparable missing or excess semantic permission coverage is reduced; incomparable cases remain distinct. | CAP-05, CAP-06, CAP-09, CAP-12 |
| PG-08 | Improve transparency and accountability of access management decisions and actions. | Authorized users can retrieve attributable decision, change and justification history within available evidence. | CAP-04, CAP-05, CAP-08, CAP-11, CAP-13 |

PG-03 expresses an existing fundamental authorization invariant: no new domain authorization without sufficient documented justification and an authorized decision; the ideal target is every effective authorization having a continuing valid basis. This is distinct from observed or configured unknown access. Business context is required when applicable, not an artificial prerequisite for every infrastructure or technical need. The exact justification taxonomy and continued-validity evaluation belong to later analysis; duration is a separate dimension.

PG-09 concerns explainability of communications and their business/technical significance; PG-01 concerns underlying knowledge quality, PG-05 investigation efficiency and PG-08 accountability. PG-10 concerns manipulation and reuse rather than mere data acquisition (PG-04). PG-11 concerns individual resource-scoped awareness and agency; PG-12 concerns distributed organizational onboarding and safe transition. Review these overlaps when selecting goals; combine candidates only if their intended outcomes and consumers justify it.

## Use in product planning

1. Confirm the beneficiary, problem, desired outcome, relevant scope and evidence of value for selected goals.
2. Use goals and the Capability Map to select a bounded Target State. Consider existing implementation evidence when it materially informs the decision; a complete AS-IS assessment is not a prerequisite. Identify gaps material to that outcome and plan a useful increment in the [Product Roadmap](roadmap.md).
3. Validate the delivered increment against the selected outcome, relevant operational scenarios and its agreed success criteria. Refine goals as actual feedback becomes available.

Do not require detailed goals or metrics for every capability before delivering useful increments. No goal is yet selected as the next delivery objective by this document. The CAP-05 assessment pilot remains separate historical research ([PR #186](https://github.com/lehater/napms-2/pull/186)); it does not select an increment.

## Basis

- Accepted [Product Vision and Capability Map, PR #185](https://github.com/lehater/napms-2/pull/185).
- [Hierarchical capability identifiers, PR #187](https://github.com/lehater/napms-2/pull/187).
- [Engineering Profile, PR #183](https://github.com/lehater/napms-2/pull/183).
- Owner discussion of goal candidates, communication explainability and manipulation, resource-scoped responsibility and authority, justified access, the long-term ideal, and distributed onboarding. The hard/soft transition scenarios remain candidates for operational use. The owner-confirmed 2026-12-14 capability revision supersedes the earlier transitional-exception proposal and defers concrete configuration change and execution. Detailed formulations and measures remain proposals for review, not final owner acceptance.

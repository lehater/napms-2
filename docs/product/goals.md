# NAPMS-2 — Product Goals

**Status:** PROPOSED — candidate goals for owner review; no delivery priority, quantitative target or implementation commitment is approved by this document.

## Purpose

Define the desired user and organizational outcomes that guide target-state selection, gap analysis, the Product Roadmap and validation of delivered value.

Inputs: [Product Vision](vision.md), including agreed scope and stakeholder needs, and the [Capability Map](capability-map.md). The map describes target abilities; goals explain why achieving selected outcomes matters. Multiple capabilities may contribute to a goal, and a capability may support multiple goals. Assessment evidence and user needs inform selection and prioritization. This document neither changes the agreed scope nor declares current capability coverage.

## PG-09 — Explainable purpose, justification and business criticality of network communications

**Desired outcome:** authorized users can determine why a network communication is needed, what business processes or technical purposes it supports, how critical its disruption would be where assessable, and on what basis it is permitted. Starting from a configured access permission, users can trace its known communication coverage to applicable domain interactions, authorizations and their justification; starting from a process or technical need, users can identify the relevant communications and their known policy realization.

**Value:** make network access understandable in terms of organizational purpose and operational consequences, rather than only addresses, protocols and ports. Support accountable review of access and better-informed changes, including identification of permissions whose justification or criticality remains unknown.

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

## Other candidate goals

The following are initial hypotheses derived from the accepted Vision and Capability Map. They require owner validation, prioritization and appropriate success criteria. IDs are provisional discussion references; order is not priority. PG-09 is elaborated above because the owner raised it explicitly, not because its delivery priority is established.

| ID | Desired outcome | Candidate evidence of value | Contributing capabilities |
|---|---|---|---|
| PG-01 | Improve reliability and currency of resource and application communication knowledge. | Known catalogue gaps, conflicts and stale information decrease in a defined scope. | CAP-01, CAP-02, CAP-07 |
| PG-02 | Reduce effort and elapsed time to establish justified network access. | Comparable request journeys require less manual effort and time without weakening authorization or justification. | CAP-03, CAP-04, CAP-05 |
| PG-03 | Reduce the risk of retaining unjustified or obsolete network access. | Access requiring review is identifiable; authorized withdrawals are reflected in required policy and configured-policy conformity can be reassessed separately. | CAP-03, CAP-04, CAP-05, CAP-10 |
| PG-04 | Reduce effort to obtain and process connectivity-relevant technical information. | Comparable evidence intake, normalization and recognition work requires less manual handling while retaining provenance and limitations. | CAP-06, CAP-07 |
| PG-05 | Reduce effort and time to investigate known network communications and access questions. | Analysts obtain an evidence-qualified explanation more efficiently; no claim of independent reachability determination. | CAP-06, CAP-07, CAP-08 |
| PG-06 | Reduce the risk of disrupting dependent business or technical services during infrastructure and network policy changes. | Affected dependencies and uncertainties are identified before a change; subsequent outcomes are assessed where evidence permits. | CAP-01, CAP-03, CAP-08, CAP-09, CAP-10 |
| PG-07 | Reduce confirmed discrepancies between required and configured network policy in managed scope. | Comparable missing or excess semantic permission coverage is reduced; incomparable cases remain distinct. | CAP-05, CAP-06, CAP-09, CAP-10 |
| PG-08 | Improve transparency and accountability of access management decisions and actions. | Authorized users can retrieve attributable decision, change and justification history within available evidence. | CAP-04, CAP-05, CAP-08, CAP-11 |

PG-09 concerns the explainability of communications and their business/technical significance; PG-01 concerns the quality of underlying knowledge, PG-05 the efficiency of investigation, and PG-08 accountability for decisions. Review these overlaps when selecting goals; combine candidates only if their intended outcomes and consumers justify it.

## Use in product planning

1. Confirm the beneficiary, problem, desired outcome, relevant scope and evidence of value for selected goals.
2. Use goals and the Capability Map with evidence-based AS-IS assessment to select a bounded Target State. Identify gaps material to that outcome and plan a useful increment in the [Product Roadmap](roadmap.md).
3. Validate the delivered increment against the selected outcome and its agreed success criteria. Refine goals as actual feedback becomes available.

Do not require detailed goals or metrics for every capability before delivering useful increments. No goal is yet selected as the next delivery objective by this document. The CAP-05 assessment pilot remains a separate proposal.

## Basis

- Accepted [Product Vision and Capability Map, PR #185](https://github.com/lehater/napms-2/pull/185).
- [Hierarchical capability identifiers, PR #187](https://github.com/lehater/napms-2/pull/187).
- [Engineering Profile, PR #183](https://github.com/lehater/napms-2/pull/183).
- Owner discussion of deriving goal candidates from the Capability Map and determining the purpose, process dependencies and criticality of access-list-controlled communications. The detailed formulation and success measures above are proposals for review, not a record of final owner acceptance.

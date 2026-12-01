# NAPMS-2 — Product Vision

**Status:** PROPOSED — pending owner acceptance. Contract: [Product Vision v0.1](../../engineering/contracts/product-vision.md).

## Vision Statement

NAPMS-2 manages justified network connectivity in an organization's infrastructure. It connects business intent, authorized access decisions and technical evidence to form, explain and assess a vendor-neutral desired network access policy.

The intended change is to replace fragmented descriptions of communication needs, access approvals and technical rules with a coherent view of which access is justified, who authorized it, what is known about its technical realization and where discrepancies require attention.

## Target Users

These are product roles, not an IAM or organizational model. One person may perform several roles subject to the applicable authority.

| User | Context and need |
|---|---|
| Resource and deployment steward | Maintains reliable knowledge of resources, logical endpoints, addresses and deployed components. |
| Communication profile steward | Describes reusable directed application-component interactions independently of deployments and IP addresses. |
| Business process owner / need owner | Records why communication is needed in a business process, when that context is known. |
| Access requester | Identifies the intended communication and initiates a justified request within their authority. |
| Authorized decision maker | Evaluates the requested access and its justification and authorizes or rejects it. |
| Network policy operator | Obtains and explains desired policy, evaluates address completeness, and investigates discrepancies with technical evidence. |
| Network or security analyst | Imports and interprets technical artifacts, identifies candidate communications and supports reconciliation and review. |

The initial roles derive from previously accepted scenarios and historical needs research; the analyst role follows the extended evidence-handling scope. Applicability in a particular organization and actual user outcomes remain to be validated.

## Problem and Needs

Business intent, authorization, configured access and observed traffic are distinct facts. Treating them as interchangeable obscures the origin of access, creates dependence on changing IP addresses and makes existing infrastructure difficult to onboard or reconcile.

| Need | Beneficiary and purpose |
|---|---|
| Maintain stable resource and endpoint descriptions with known addresses | Stewards and operators; preserve the meaning of access despite address changes or missing data. |
| Reuse application communication descriptions across deployments | Profile and resource stewards and requesters; identify the participants and traffic semantics. |
| Record business needs independently of authorization, where known | Process owners, requesters and decision makers; explain the purpose of communication without turning a need into a permission. |
| Initiate access from a business need, technical evidence or another justified initiative | Requesters and analysts; onboard existing infrastructure without first modeling every business process. |
| Obtain explicit authorized decisions with traceable justification | Decision makers and requesters; distinguish authority to act from authorization of traffic. |
| Obtain an explainable desired policy with visible address and business-context gaps | Operators and authorized users; understand what is authorized, why and for which evaluation time. |
| Retain and interpret historical and current network artifacts | Analysts and operators; preserve provenance and enable subsequent analysis and reprocessing. |
| Compare technical evidence with desired policy and identify discrepancies and uncertainty | Analysts, operators and decision makers; determine whether policy, technical realization or underlying knowledge requires correction. |

Changing or withdrawing existing access is a known additional need, distinct from rejecting a new request. Its long-term scope remains subject to Q1.

## Expected Value

- Reuse knowledge of application communications across deployments instead of repeatedly defining access solely by IP address.
- Explain authorized access through its subject, source, justification and decision; expose missing business context rather than inventing it.
- Onboard existing infrastructure incrementally using technical evidence and authorized review.
- Distinguish intended policy from configured and observed connectivity; identify differences and support informed corrective decisions.
- Provide vendor-neutral desired policy suitable for further processing, with explicit address incompleteness rather than silently dropping access.

These are expected outcomes, not measured benefits, guarantees of security or claims of implementation readiness.

## Product Concept

NAPMS-2 combines business-driven and evidence-driven access governance with policy assessment. It maintains the distinction between desired policy, configured permissions and observed communications.

### Product responsibility

| Area | Conceptual responsibility |
|---|---|
| Connectivity knowledge | Relate stable resources and endpoints, communication profiles, deployments, business processes and communication needs where known. |
| Access governance | Identify the access subject and its origin; support justified requests, separate authority checks and explicit authorized decisions. Preserve the subject and decision provenance across address changes. |
| Desired policy | Provide traceable requests, decisions and canonical authorized access rules; expose current or selected vendor-neutral policy with participant identities, traffic semantics, known addresses or explicit incompleteness, provenance and a consistent evaluation time. |
| Technical evidence | Receive, register, retain and interpret artifacts such as historical firewall configurations, current firewall configurations and traffic observations. Preserve source, time and context and retain original artifacts independently of their interpretation. Relate interpreted evidence to known communications and expose unresolved or ambiguous matches. |
| Policy assessment | Compare relevant interpreted evidence with the applicable desired policy; identify differences, evidence limitations and uncertainty. Support review of candidate changes to desired policy or its technical realization, or requests for clarification. |

BusinessProcess and ConnectivityNeed are optional business context for a request in the **target product**. A request may originate from a business need, technical evidence or another justified initiative. Its subject and provenance must be identifiable; authorization requires sufficient documented justification and an authorized decision. Technical evidence alone is not authorization. Business context may be established or enriched later, and its absence must remain visible.

Imported evidence can supply candidates for access requests after recognition and review; it does not directly create authorized rules. Evidence can also be compared against existing desired policy. A discrepancy alone does not determine which side should change. Submitting a discrepancy for access approval is one possible disposition, not a mandatory workflow. The exact disposition process and technical correction mechanism remain to be defined.

Historical configuration, current configuration and observed traffic have different meanings. A configuration snapshot is evidence of configured state within its scope and time, not proof of traffic reachability. Observed traffic is not proof of authorized access, and absence of observed traffic is not proof of denial. Comparisons must respect evidence type, coverage and time; incomparable cases remain explicit.

Existing distinctions remain: a need is not permission; authority to request, decide and obtain policy is checked separately; rejection of a new request does not revoke existing access or imply technical DENY; incomplete addresses do not invalidate authorization. The target optional business context is a product decision, not an assertion that current implementation already supports it. Existing OpenSpec and [domain obligations](../domain.md) remain in effect until changed through the established workflow.

### Scope boundaries and open decisions

The responsibilities above define the target direction agreed or proposed for owner acceptance in this PR. They do not automatically promote all former candidate or out-of-plan capabilities, mandate the next release, or replace accepted system specifications.

| ID | Boundary or question | Disposition |
|---|---|---|
| Q1 | Access lifecycle and business basis | Whether managed withdrawal and ongoing review of existing justification are part of the target scope still needs explicit owner confirmation; recommended for inclusion. Detailed authority and history remain for later analysis. |
| Q2 | Connectivity analysis | Artifact intake, retention, interpretation, recognition and comparison with desired policy are in target scope. Further Checker, inventory, risk/impact analysis, reporting, extended history and external identity/CMDB integration are not automatically accepted; refine their scope and priority separately. |
| Q3 | Policy realization | Comparison and identification of candidate technical corrections are in target scope. Specific enforcement placement, provider-specific policy generation, change execution and independent post-change confirmation require further scope decisions. Automatic device configuration changes are not assumed. |

Production IAM, production deployment and operational monitoring were outside the accepted local MVP; their future scope depends on delivery and operational goals. NAPMS-1 is a knowledge source, not a commitment to reproduce its code, history, architecture or Harness. Universal IAM, a generic workflow engine and management of all infrastructure are not implied by the product purpose.

Assumption: the target organization has distributed responsibility for resources, applications, business processes and network access. Role allocation, scale, metrics, integrations and operating requirements are not yet established. Resolve material scope decisions before claiming a complete target map; use bounded mapping for agreed scope and retain other candidates separately.

### Delivery planning

The immediate goal is a useful, verifiable working increment. Backend and HTTP API may be sufficient for the next delivery without a mandatory full frontend. Delivery goals, release scope, sequence and acceptance evidence belong to the [Product Roadmap](roadmap.md) and subsequent planning. Server-side authorization, domain invariants and end-to-end verification remain necessary.

### Basis

- [Previous Product Vision and Roadmap](https://github.com/lehater/napms-2/blob/b3feecdb4c02ce40f6fdb2a1d645e5a6ed84611a/docs/product/roadmap.md) and [historical product foundation](../product.md).
- [Existing Capability Map](capability-map.md) and [User Journeys](../research/user-journeys.md): prior accepted, candidate and out-of-plan distinctions; historical scenarios are not automatic commitments.
- [Engineering Profile](../../engineering/README.md) and [PR #183 disposition](https://github.com/lehater/napms-2/pull/183#issuecomment-7307210143).
- Owner clarifications on technical artifact intake, comparison and optional business context (2026-12-01), recorded in [PR #184](https://github.com/lehater/napms-2/pull/184).

# CAP-02 and CAP-03 — Application and business connectivity capability boundaries

**Status:** RESEARCH / PROPOSED — owner discussion, 2026-12-14. Preliminary target-capability review, not an AS-IS assessment or accepted scope/specification change.

**Baseline:** [Capability Map](../capability-map.md) (main blob `c2acf0a42819dcf3d61812cdb6987e11e4b4a17e`); [Product Vision](../vision.md). Apply the proposed [capability decomposition principles](https://github.com/lehater/napms-2/pull/200). Related resource review: [PR #201](https://github.com/lehater/napms-2/pull/201).

## CAP-02 — Application Communication Management

Maintain reusable descriptions of application network communications and the association of application component roles with actual resources, exclusively to support network access management and recognition of communications.

Owner clarifications:

- An application profile is a reusable description of its network communications, independent of concrete IP addresses and deployments.
- Components and directed interactions are constituents of a profile, not separate product capabilities at the current modeling depth.
- A single profile can be reused for multiple independent deployments on different resources.
- Deployment knowledge exists to identify which application components are placed on which resources and to explain communications in terms of applications. Actual software deployment or deployment orchestration is outside the responsibility of NAPMS-2.

**Preliminary disposition:** retain CAP-02 as one capability, tentatively renamed Application Communication Management. CAP-02.01–.04 remain constituent responsibilities to be elaborated at the functional/domain level when needed; no separate L2 capabilities proposed at this depth.

## CAP-03 — Business Connectivity

Maintain the business context and needs that explain why network access is required and how important it is.

| Proposed child ability | Responsibility |
|---|---|
| Business Process Management (current CAP-03.01) | Maintain information about business processes, their relevance and criticality solely for network access justification and analysis. |
| Connectivity Need Management (current CAP-03.02) | Establish and maintain identifiable communication needs for business processes independently of access request submission or authorization. |

Owner clarifications:

- A connectivity need is a separately managed object linking a business process, an application communication profile and directed interaction, and the participating resources/component placements. It describes needed communication before authorization; a need may exist without a submitted request or a favorable decision.
- Distinguish the need (what communication is needed and why), request (submission for access), decision (authorization outcome), and policy permission (authorized coverage). The owner described approval as a status associated with the need; its exact authoritative representation and cardinalities remain for CAP-04/CAP-05 and subsequent domain analysis.
- An authorized user maintains the relevance of business processes and other applicable objects within their authority. The owner proposes that a need has no independent relevance status: its relevance derives from the required constituent objects. Loss of relevance of any mandatory constituent makes that need ineligible to contribute to the current required policy, even if it was previously approved.
- Approval and relevance are distinct. Under this proposed rule, only approved and relevant needs are candidates to contribute to current required policy; other applicable authorization, validity and materialization conditions still apply. Preserve prior decisions and independently justified coverage. Excluding a need's contribution does not itself alter device configuration.

**Preliminary disposition:** retain CAP-03 with the two child responsibilities above. CAP-03.03 Continuing Relevance of Needs is not proposed as a separate capability: derived relevance is a business rule, and investigating outdated needs is an analytical scenario supported by CAP-08.

## Deferred decisions and reconciliation

- Whether a need can be withdrawn independently of its constituents, and the exact semantics of reactivation, revocation, multiple authorization bases, and policy eligibility, remain for CAP-04/CAP-05 and later requirements/domain analysis. Do not equate loss of relevance with erasure of an authorization decision or automatic reauthorization on restored relevance.
- The reviewed need is business-process-based. The current Vision also supports technically justified access without a business process; this discussion does not remove that scope.
- Reconcile the proposed changes with the Vision, existing obligations, scenario descriptions and affected capability references before accepting a revised map. Preserve stable identities where appropriate and record retirements/successors according to the capability-map contract.

No implementation assessment, architecture decision, MVP commitment, priority or specification change is made.

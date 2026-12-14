# CAP-01 — Resource Management: capability boundary review

**Status:** RESEARCH / PROPOSED — owner discussion, 2026-12-14. Preliminary target-capability review, not an AS-IS assessment or accepted scope change.

**Baseline:** [Capability Map](../capability-map.md) (main blob `c2acf0a42819dcf3d61812cdb6987e11e4b4a17e`); [Product Vision](../vision.md). Apply the proposed [capability decomposition principles](https://github.com/lehater/napms-2/pull/200).

## Owner clarifications

- NAPMS-2 maintains resource knowledge only to support network access and communication policies; it is not a general infrastructure inventory.
- A resource represents an identifiable real-world network participant capable of having an IP address (server, workstation, network device or other infrastructure object). Resource identity is independent of address assignments.
- An IP address can be reassigned from one resource to another without changing either resource's identity. Model relevant address assignments and their changes. Handling simultaneous duplicate assignments remains an open rule, not a capability decision; the current non-conflicting-address-space baseline remains unchanged until reviewed. Whether resources with unknown addresses are admitted was not explicitly resolved by this discussion.
- Affiliation, responsible parties, location and status are maintained only as needed for other product abilities, such as visibility, access decisions, recognition and policy generation. Resource responsibility is not itself access authority.
- Application component placement relates application communication profiles to resources and thus to their network addresses; placement remains the responsibility of CAP-02.
- Full resource retirement means that the retired resource no longer needs network access. The current required policy excludes permissions attributable to its retired participation. Existing unrelated or independently justified coverage must remain intact. Historical authorization and evidence must not be silently erased. This changes required policy, not device configuration; configured permissions are subsequently compared with required policy and any change is separately controlled.

## Proposed capability

**CAP-01 — Resource Management:** Maintain the identity, network address associations, relevant responsibility, affiliation and lifecycle status of resources needed for forming, recognizing and analyzing network communications and access policy.

| Existing child | Preliminary disposition |
|---|---|
| CAP-01.01 Resource Identity | Constituent responsibility of Resource Management. |
| CAP-01.02 Endpoint and Address Knowledge | Constituent responsibility of Resource Management. |
| CAP-01.03 Resource Affiliation and Responsibility | Constituent responsibility of Resource Management. |
| CAP-01.04 Resource History | Treat history retention and retrieval as candidate cross-cutting/functional obligations; no separate capability established at this depth. |
| CAP-01.05 Resource Retirement Management | Treat resource retirement as a scenario using resource management, access/policy lifecycle, analysis where needed, and policy generation/comparison. A distinct coordinated-workflow ability is not established by this discussion. |

No separate L2 capabilities are proposed at this stage. This does not remove existing responsibilities or obligations. Reconcile the Vision, existing specifications, scenario descriptions, and affected CAP references before accepting a revised map; record retired identities/successors in accordance with the capability-map contract. Detailed state transitions, address conflicts, withdrawal semantics and historical retention belong to later analysis as needed.

No architecture, implementation, MVP priority or direct device-change commitment is made.

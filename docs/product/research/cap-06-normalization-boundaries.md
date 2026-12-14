# CAP-06 — Data normalization and communication-set boundaries

**Status:** RESEARCH / PROPOSED — owner discussion, 2026-12-14. Preliminary target-capability review, not AS-IS assessment or approved scope change.

**Baseline:** [Capability Map](../capability-map.md) (main blob `c2acf0a42819dcf3d61812cdb6987e11e4b4a17e`), [Product Vision](../vision.md), [PG-10](../goals.md#pg-10--connectivity-information-manipulation-and-reuse). Scope: CAP-06 only; relationships with CAP-08 and CAP-10 remain subject to review.

## Owner clarifications

Sources may include observed network traffic, firewall configurations, structured tables and manual input, including data already in the common representation. Source-specific conversion produces a single internal communication representation usable independently of the source format.

Three information states are distinct and retained:

| State | Meaning |
|---|---|
| Raw | Original supplied/acquired material, preserved without semantic modification. |
| Normalized | Source-qualified common internal representation, traceable to raw data and semantically faithful to the source within the supported scope. |
| Derived | Separately retained results of user-directed operations for a particular purpose, traceable to their inputs; operations do not overwrite source or normalized states. |

For a firewall ACL, normalization accounts for its applicable rule evaluation semantics, including order, permit/deny, conditions and default action. The normalized communication set represents the effective permitted coverage using positive entries only. Explicit deny rules and their original order remain available in raw source evidence; the normalized set must preserve the outcome of rule evaluation, not necessarily its syntax or ordering. This is semantic conversion, not a policy change. Unsupported or incomplete semantics must be visible; do not claim equivalence beyond the supported scope or silently treat unknown coverage as denied or permitted.

Observed traffic, configured permission coverage, manual proposals and required/authorized policy can share a communication representation without becoming equivalent assertions. Preserve their meaning, provenance and relevant context. A derived set or export does not authorize access or execution.

Export can use a neutral or platform-specific representation, including permit/deny when semantically appropriate, provided the represented coverage is preserved and limitations are explicit.

## Preliminary capability boundary

| Candidate ability | Responsibility and outcome |
|---|---|
| Connectivity Data Management | Acquire, preserve and normalize source data; provide reusable, source-qualified communication information with traceability. |
| Communication Set Management | Create, retain, revise, combine, intersect, subtract, consolidate, deliberately modify and export communication sets from suitable inputs without altering source states. |
| Connectivity Analysis (existing CAP-08) | Answer connectivity questions and provide analytical findings; not responsible for normalization or general-purpose set manipulation. Its detailed boundary remains unreviewed. |

Preliminary disposition of current CAP-06 children:

- CAP-06.01–.03: data management.
- CAP-06.04: ACL semantic interpretation is part of normalization at the product level, not connectivity analysis. Existing CAP-06.02 and .04 distinguish normalized ordered rules from effective coverage; the proposed common representation revises that distinction. Internal intermediate representations are not ruled out.
- CAP-06.05–.06: communication-set management.

The two candidate abilities have different outcomes: preparation of reliable common-format source data versus independent manipulation and reuse of communication sets (PG-10). Their final L1 placement, naming, identity changes and affected references require joint review. No new CAP IDs are assigned here.

## Deferred decisions

- Review CAP-08 and CAP-10 boundaries before revising the canonical map, Vision and affected references.
- Establish exact semantic scope, handling of incomplete source semantics, provenance/revision rules and export equivalence in later analysis as needed.
- Adapter composition, shared conversion modules, persistence design, data schema and algorithms are architecture/implementation matters, not decisions of this review.

No implementation assessment, priority, MVP commitment, specification change or task assignment is made by this note.

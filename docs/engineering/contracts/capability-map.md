# Product Capability Map — contract v0.4

Status: ACCEPTED — owner-confirmed on 2026-12-16 for the next-slice method trial; effective upon integration of [PR #212](https://github.com/lehater/napms-2/pull/212). v0.3 was owner-confirmed 2026-12-14 and integrated in [PR #203](https://github.com/lehater/napms-2/pull/203).

## Responsibility

A Product Capability is a stable ability of the software product to enable a meaningful outcome within its responsibility, independently of implementation. The map is the canonical hierarchy of target capabilities in the agreed product scope, not the organizational process, code inventory, requirements catalog or release plan.

Inputs: Product Vision, agreed product scope and relevant known stakeholder needs; product goals, operational scenarios and candidate actor goals/use cases as useful for discovery and coverage checks. These may share documents. Consumers: capability assessment, target selection, functional analysis, requirements and review.

## Required content

Identify the product and reference the Vision, agreed scope and needs. One Markdown table:

| ID | Parent | Name | Description |
|---|---|---|---|
| Existing or new stable ID | Parent ID or — | Name of ability | Distinct ability and meaningful outcome |

Scope clarification, Basis (source or rationale), and Notes are optional fields or referenced notes when needed. Every capability must have an explainable basis; an explicit reference or rationale is required when the basis is not evident from the agreed inputs. Enabling capabilities may be justified through the abilities or constraints they support. Security abilities can be capabilities; cross-cutting obligations belong to requirements.

## Capability boundaries and decomposition

- Capability: what the product can do to enable a distinct, meaningful and assessable outcome. A capability may depend on other capabilities; independent execution or standalone commercial value is not required.
- Operational scenario: intended work in its operating context, potentially involving multiple actors, external responsibilities and several system Use Cases. Use case: a set of possible interactions across the system boundary to pursue an actor goal while protecting relevant stakeholder interests. A capability may support many scenarios/use cases and a scenario/use case may use several capabilities. Early actor-goal and scenario analysis can uncover or test candidate abilities; it does not prescribe a one-to-one mapping or require a complete Use Case Model before capability analysis. Keep scenarios and use cases in their owning artifacts and reference capabilities rather than duplicating them in the map.
- Function: behavior that realizes or supports a capability. Requirements specify obligations, constraints and quality properties; architecture specifies how the system is organized. Neither a function, requirement nor implementation element is automatically a separate capability.
- Decompose by semantic responsibility and outcome, not by workflow steps, input sources, output formats, filters, actors or implementation components. Group related abilities at a consistent abstraction level; do not introduce a separate capability for each variant of an existing ability without a distinct outcome or responsibility.
- For a proposed composite capability, identify the outcome and responsibility not already covered by its contributing capabilities. If the proposal only combines existing abilities to accomplish a particular goal, record it as a scenario instead. If it adds a meaningful ability (for example, managing a persistent coordinated workflow or its accountable state), it may be justified as a capability.
- Check candidate boundaries against neighboring capabilities: identify what each owns, what it consumes or produces, and what it does not own when the distinction matters. Reuse shared abilities rather than duplicate them under different scenario names. Dependencies and shared use do not imply parent-child relationships.
- Distinguish target-scope decisions from delivery prioritization. A deferred but justified target ability may remain in the map; an unsubstantiated candidate remains a proposal until its need and scope are established. Do not remove obligations or stakeholder needs merely because a scenario is reclassified.

## Structure and identity

- The logical root is the product. Every node is a capability; one parent per non-root node. Parent expresses semantic decomposition, not implementation, sequencing or dependency. No cycles or duplicate IDs.
- L1–L2 initially; deepen only where it improves distinction, assessability or target selection. Children should adequately cover their parent's responsibility at the chosen depth.
- Functions and subfunctions belong to Functional Model; functions may support multiple capabilities through references. API, UI and CLI are channels, unless an independently meaningful product ability is justified.
- Use hierarchical capability IDs: `CAP-NN` for L1 and `CAP-NN.NN` for L2, with two-digit positive numbers. The L2 prefix must equal the parent ID; the Parent column remains explicit. Allocate the next unused number after the highest number previously allocated within the relevant group; do not reuse retired identifiers or renumber on display-order changes.
- Preserve IDs while both meaning and parent remain unchanged. A change of parent requires a new ID under the destination parent, retirement of the old ID and explicit reconciliation of affected references. Review identity on splits/merges. Retain a historical record of retired CAP identifiers and any successor IDs, where applicable, in the canonical map's historical references. Record the one-time migration from `Cxx` in the canonical map; keep earlier evidence bound to its original definitions and do not rewrite it as evidence of broader outcomes. No second identifier scheme or runtime alias mechanism is required.
- Do not store implementation status, release, priority, endpoints or tests in the map. Evidence and selected delivery scope belong to their own logical representations.

## Quality and acceptance

| Severity | Check |
|---|---|
| P0 | Nodes represent product capabilities in the agreed scope; unique identities, valid tree and matching hierarchical ID prefixes; no mixing of target, implementation or work items. |
| P0 | Known material needs assigned to product responsibility are covered or explicitly dispositioned; unresolved material scope/coverage questions are visible and prevent unsupported completeness claims. |
| P1 | Capabilities have distinct, meaningful and assessable outcomes; parent-child decomposition is coherent and sufficiently complete at the selected depth. |
| P1 | Inclusion is justified by Vision, scope and needs, directly or indirectly; implementation and channels do not drive identity. |
| P1 | The hierarchy decomposes capabilities by semantic responsibility and outcome, not scenario sequence or variants. Composite nodes add a meaningful ability beyond reuse of existing capabilities; overlapping responsibilities are resolved or explicitly identified. |
| P2 | Consistent terminology, stable identifiers and readable organization. |

Record PASS, FAIL or NOT ASSESSED with evidence/findings. Jointly review Vision and map; resolve P0/P1 findings before accepting the pair for capability assessment. P2 may be deferred. Coverage is relative to agreed scope and known needs, not proof of an exhaustive future product.

## Representation and sources

Update the existing canonical capability map if possible, preserving meaningful identities and links. No separate JSON/YAML, graph engine or skill required.

Basis: [Capability Map research](../research/capability-map.md) (PR #180), including TOGAF Business Capabilities, ArchiMate, BIZBOK, SEBoK and NASA; the tree and fields are project tailoring. [Product Vision contract](product-vision.md) defines the upstream product context.

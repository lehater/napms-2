# Product Capability Map — contract v0.2

Status: PROPOSED — effective after owner acceptance and integration.

## Responsibility

A Product Capability is a stable ability of the software product to enable a meaningful outcome within its responsibility, independently of implementation. The map is the canonical hierarchy of target capabilities in the agreed product scope, not the organizational process, code inventory, requirements catalog or release plan.

Inputs: Product Vision, agreed product scope and relevant known stakeholder needs; goals and scenarios as useful. These may share documents. Consumers: capability assessment, target selection, functional analysis, requirements and review.

## Required content

Identify the product and reference the Vision, agreed scope and needs. One Markdown table:

| ID | Parent | Name | Description |
|---|---|---|---|
| Existing or new stable ID | Parent ID or — | Name of ability | Distinct ability and meaningful outcome |

Scope clarification, Basis (source or rationale), and Notes are optional fields or referenced notes when needed. Every capability must have an explainable basis; an explicit reference or rationale is required when the basis is not evident from the agreed inputs. Enabling capabilities may be justified through the abilities or constraints they support. Security abilities can be capabilities; cross-cutting obligations belong to requirements.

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
| P2 | Consistent terminology, stable identifiers and readable organization. |

Record PASS, FAIL or NOT ASSESSED with evidence/findings. Jointly review Vision and map; resolve P0/P1 findings before accepting the pair for capability assessment. P2 may be deferred. Coverage is relative to agreed scope and known needs, not proof of an exhaustive future product.

## Representation and sources

Update the existing canonical capability map if possible, preserving meaningful identities and links. No separate JSON/YAML, graph engine or skill required.

Basis: [Capability Map research](../research/capability-map.md) (PR #180), including TOGAF Business Capabilities, ArchiMate, BIZBOK, SEBoK and NASA; the tree and fields are project tailoring. [Product Vision contract](product-vision.md) defines the upstream product context.

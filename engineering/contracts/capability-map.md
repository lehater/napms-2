# Product Capability Map — contract v0.1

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
- Preserve existing IDs if meaning is preserved; do not rename, renumber or reuse retired IDs solely for formatting. Inspect historical references on splits/merges. New IDs follow a compatible stable convention.
- Do not store implementation status, release, priority, endpoints or tests in the map. Evidence and selected delivery scope belong to their own logical representations.

## Quality and acceptance

| Severity | Check |
|---|---|
| P0 | Nodes represent product capabilities in the agreed scope; unique identities and valid tree; no mixing of target, implementation or work items. |
| P0 | Known material needs assigned to product responsibility are covered or explicitly dispositioned; unresolved material scope/coverage questions are visible and prevent unsupported completeness claims. |
| P1 | Capabilities have distinct, meaningful and assessable outcomes; parent-child decomposition is coherent and sufficiently complete at the selected depth. |
| P1 | Inclusion is justified by Vision, scope and needs, directly or indirectly; implementation and channels do not drive identity. |
| P2 | Consistent terminology, stable identifiers and readable organization. |

Record PASS, FAIL or NOT ASSESSED with evidence/findings. Jointly review Vision and map; resolve P0/P1 findings before accepting the pair for capability assessment. P2 may be deferred. Coverage is relative to agreed scope and known needs, not proof of an exhaustive future product.

## Representation and sources

Update the existing canonical capability map if possible, preserving meaningful identities and links. No separate JSON/YAML, graph engine or skill required.

Basis: [Capability Map research](../research/capability-map.md) (PR #180), including TOGAF Business Capabilities, ArchiMate, BIZBOK, SEBoK and NASA; the tree and fields are project tailoring. [Product Vision contract](product-vision.md) defines the upstream product context.

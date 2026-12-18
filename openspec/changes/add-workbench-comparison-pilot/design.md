# Workbench comparison pilot design record

## Context

The [Workbench architecture](../../../docs/architecture/workbench-comparison.md) owns the component boundaries, data interpretation, source membership, persistence and API behavior. The [REAL view](../../../docs/ux/workbench-comparison.md) owns presentation. The documents share the exactness examples in [the spec delta](specs/workbench-comparison/spec.md).

## Goals / Non-Goals

Deliver the API checkpoint and then one owner-usable comparison view. Do not select operational input formats, modify the catalogue or change existing policy or export behavior.

## Decisions

Keep Workbench admission/comparison separate from existing policy-rule types. Use the existing runtime and authority framework. Preserve an exact, disjoint result with interpretable source membership; save explicitly and do not mutate inputs. See the linked architecture for the initial evaluation and save design and its trade-offs.

## Risks / Trade-offs

- Materialized sector counts may grow quickly; validate by inspecting the dense case and fail explicitly if exact evaluation cannot complete.
- Separate UI render review from automated tests. No production mock data or added CI gate.
- No migration of existing business data or declarations of capacity supported by this change.

# Workbench comparison pilot proposal

## Why

The accepted Workbench target has no implemented vertical slice for comparing communication coverage. This pilot verifies exact comparison, source inspection and explicit retention in one owner-usable experience before adding source adapters or catalogue matching.

## What Changes

- Admit two normalized, typed operands; compare exact coverage and inspect source membership.
- Explicitly save and reopen the same comparison, without mutating its inputs.
- Expose the journey in one REAL Workbench view after the API checkpoint.
- Exclude raw source adapters, catalogue matching, any policy action, cross-actor result sharing, separately reusable subsets, coverage expectations, dedicated relation findings beyond A/B membership and managed change history. Target-model obligations are not removed.

## Capabilities

### New Capabilities
- `workbench-comparison`: compare two normalized operands, inspect membership, and save and reopen an authorized result.

### Modified Capabilities
- None. Existing policy and export contracts remain unchanged.

## Impact

New Workbench API, scoped persistence and REAL route are proposed in the existing application. See the [roadmap](../../../docs/product/roadmap.md#proposed-delivery--first-workbench-pilot), [architecture](../../../docs/architecture/workbench-comparison.md) and [UI view](../../../docs/ux/workbench-comparison.md). No new runtime or external service is required by the proposal.

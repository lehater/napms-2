# Workbench comparison: first pilot design

**Status: PROPOSED.** Scope: [first pilot](../product/roadmap.md#proposed-delivery--first-workbench-pilot), [UC-07/08/09/12](../system/use-cases.md), [SR-CW-001–008 and comparison/save/access requirements](../system/workbench-requirements.md), and the [accepted refinement](https://github.com/lehater/napms-2/pull/221#issuecomment-7796780784). This design is neither an implementation inventory nor a new target-model baseline.

## Components and trust boundaries

```text
Existing REAL shell → Workbench comparison view → FastAPI Workbench boundary
                                                ├─ existing auth and grant enforcement
                                                ├─ typed admission and pure comparison
                                                └─ comparison repository → SQLite
```

- Owner-supplied normalized data enter through explicit admission. A malformed fragment invalidates the submitted operand; no silent partial admission. Use synthetic data for verification. The pilot has no parser for device formats or observed-flow exports.
- Keep Workbench values separate from authorization subjects, policy rules and existing application Traffic Clauses. The latter reject port 0 and have different invariants. Reuse the local runtime and server-side authorization mechanisms, not existing policy-rule semantics or implicit grants. Keep the existing server-side checks for compare, save and retrieval; no new roles, grants, or source-level authorization in the pilot. Record attributable named-save outcomes and insufficient-authority rejections under SR-CW-100–105/134; do not introduce general transformation history.
- The API boundary owns validation, authority, error mapping and serialization. Comparison is a deterministic calculation with no database or network access. The repository owns atomic persistence and scoped retrieval. Follow the [REAL UI contract](../ux/real-ui-conformance.md).

## Single-operator local pilot

The authenticated operator supplies both normalized inputs directly. Bind the saved result and any save attempt to that operator's existing server-verified identity. The same operator can reopen the result and see the full A/B geometry and submitted fragment evidence. The pilot has no result sharing, delegated readers, linked external originals, or per-fragment permission scheme. Another authenticated actor cannot open the result or recover its save attempt; the API does not expose a sharing endpoint. Source context remains a caller-supplied claim, not verification of network behavior.

## Semantic and persistence design

- Model an operand with its interpretation, source/assertion context, and typed fragments. Start with accepted IPv4 and applicable TCP/UDP ranges, including zero, and unambiguous protocol-only selectors without fabricated ports. Preserve joint dimensions. Normalize representation, never broaden coverage. Reject unsupported membership-affecting constraints or inability to establish a common interpretation.
- Partition the union into disjoint regions homogeneous in applicable source membership. Each complete region carries its A/B membership and attributable operand-local fragment references; same-side duplicates do not create coverage. Geometry need not be uniquely minimal. Test exact set meaning and membership, not arbitrary decomposition or sort order.
- First candidate is a small exact interval implementation, partitioning only at relevant inclusive range boundaries within the typed protocol domain. Check representability and blow-up on the synthetic and dense cases before committing to it. Do not select a library or assume a full Cartesian grid. If the operation cannot complete exactly, return an explicit non-success outcome, never an approximate result. Numerical limits are not yet product commitments.
- A saved comparison is an named result with immutable coverage, stable identity and creation time, not a mutation of either input or an authorization. Persist geometry, interpretation/context and interpretable construction-time membership together. References to directly submitted fragments must remain intelligible when no separate input artifact exists. Do not copy or infer catalogue attributes. No auto-save, revisions, catalogue links or automatic replay in this pilot.

## Boundary contract for implementation

| Interaction | Success | Non-success |
|---|---|---|
| Compare two operands | Inspectable unsaved comparison, including valid empty groups and source references | Invalid operand, incompatible interpretation, unsupported semantics or incomplete evaluation are distinguishable; no partial success |
| Explicitly save comparison under a name | Stable result reference; reloading is not a recomputation | Reject unauthorized or invalid requests; persistence is atomic |
| Retrieve saved comparison | Show saved geometry and construction-time membership under current authority | No disclosure of protected existence, geometry or source details |

For a save request, persist only a server-verified result. Do not trust client-supplied result geometry or contributor claims; carry the validated result through a server-controlled reference or re-verify from the submitted operands. For the proposed pilot, re-evaluate the *same normalized input snapshot* on explicit save, with no background working-state store; persist only if the server can establish that it is the comparison the caller inspected, including its geometry, contributor membership, interpretation and material assertion context. A server-verified binding to the inspected result is required; the client may not assert equivalence. If re-evaluation differs or cannot be verified, do not persist a silently different result; show an explicit failure and allow a fresh comparison. Do not re-read mutable source data for this action. Establish availability before reporting success. An uncertain save must be resolvable by a caller-scoped request identity, not by guessing from a matching name. If measured runtime makes that approach impractical, make the alternative visible rather than silently changing the contract.

## Keep save recovery small

A save attempt has one opaque request identity. For that attempt, the browser checks or retries using the same identity; the server returns the already saved reference if it committed. If it cannot yet establish an outcome, show an unresolved status instead of guessing that nothing was saved. A deliberate new save gets a new identity even with the same name. No background job, autosave, draft store or separate recovery screen is needed.

Keep the result and mandatory named-save evidence in one SQLite transaction. If that evidence cannot be written, roll back and do not claim success. A lost response after a commit is resolved by the original attempt identity. If the atomicity invariant is ever violated, do not report ordinary success or non-retention; report the anomaly for authorized reconciliation under SR-CW-112. No separate audit subsystem is introduced.

## Verification

Use the [OpenSpec scenarios](../../openspec/changes/add-workbench-comparison-pilot/specs/workbench-comparison/spec.md) as the exactness examples, API tests for scoped authority, save/rejection evidence and saved retrieval, and one REAL Playwright path on test SQLite. Report unrun checks and actual desktop review status separately. The [view contract](../ux/workbench-comparison.md) owns presentation.

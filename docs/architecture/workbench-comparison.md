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

- Model an operand with its interpretation, source/assertion context, and typed fragments. The pilot stores one interval per applicable field, never an enumerated list of individual addresses or ports. Compact group/factorized inputs are deferred until measured input expansion justifies the extra representation. Start with accepted IPv4 and applicable TCP/UDP ranges, including zero, and unambiguous protocol-only selectors without fabricated ports. Preserve joint dimensions. Normalize representation, never broaden coverage. Reject unsupported membership-affecting constraints or inability to establish a common interpretation.
- Partition the union into disjoint regions homogeneous in applicable source membership. Each complete region carries its A/B membership and attributable operand-local fragment references; same-side duplicates do not create coverage. Geometry need not be uniquely minimal. Test exact set meaning and membership, not arbitrary decomposition or sort order.
- **Proposed pilot decision (D2):** use recursively scoped atomic intervals, one engine in the Python standard library. Bucket by typed protocol; in each active prefix split the next field by the union of A/B boundaries for fragments still active. Emit disjoint leaf sectors with all source-qualified members; if needed use a complete typed coordinate path as key. Use fixed source address → destination address → source port → destination port order where applicable. No global Cartesian grid, new dependency or minimum tiling. The [comparative experiment](../system/research/communication-set-algebra.md#14-decision-refinement-recursively-scoped-atoms-2026-12-18) supersedes the provisional overlay choice. Bound work, intermediate/output volume and fail explicitly with no result when exact materialization is outside the configured budget. Set pilot defaults from actual API/runtime checks before handoff; spike caps are not an SLA.
- A saved comparison is an named result with immutable coverage, stable identity and creation time, not a mutation of either input or an authorization. Persist geometry, interpretation/context and interpretable construction-time membership together. References to directly submitted fragments must remain intelligible when no separate input artifact exists. Do not copy or infer catalogue attributes. No auto-save, revisions, catalogue links or automatic replay in this pilot.

## Boundary contract for implementation

| Interaction | Success | Non-success |
|---|---|---|
| Compare two operands | Inspectable unsaved comparison, including valid empty groups and source references | Invalid operand, incompatible interpretation, unsupported semantics or incomplete evaluation are distinguishable; no partial success |
| Explicitly save comparison under a name | Stable result reference; reloading is not a recomputation | Reject unauthorized or invalid requests; persistence is atomic |
| Retrieve saved comparison | Show saved geometry and construction-time membership under current authority | No disclosure of protected existence, geometry or source details |

### API and wire contract (proposed)

Use the existing FastAPI authentication and `error: {code, message}` envelope. Keep Workbench routes distinct from policy rules. Do not echo submitted values in diagnostics. Section names and endpoints here describe the planned boundary, not endpoints already available.

| Request | Successful response |
|---|---|
| `POST /workbench/comparisons` with `a` and `b` | `200`: a caller-bound `comparisonId`, semantic version, operand-local display context and regions with contributors |
| `POST /workbench/saved-comparisons` with `comparisonId`, `attemptId` and `name` | `201` for the first commit; `200` with the same `resultId` on an authorized retry of that exact committed attempt |
| `GET /workbench/save-attempts/{attemptId}` | `200` only for an authorized attempt record: committed with `resultId`, definitively not retained, unresolved, or accountability incomplete. If no authorized record exists, use the same non-disclosing `404` in every case |
| `GET /workbench/saved-comparisons/{resultId}` | `200`: result identity, name, creation time, interpreted regions and captured contributors. No re-comparison |

- An operand is a list of fragments, optionally with a local display label and caller-asserted context. A fragment has a unique operand-local ID, inclusive IPv4 source and destination intervals, and tagged traffic: `tcp` / `udp` with explicit applicable inclusive port intervals, or `protocol-only` with a supported IP protocol number and **no** port fields. Use dotted IPv4 endpoints and integer ports on the wire; the same endpoint twice is one address. Full applicable range is explicit for port-bearing fragments; missing fields do not imply it and zero is a value. A supported explicit protocol-only TCP/UDP selector covers its full applicable port domain during comparison, while source evidence retains its protocol-only form. Empty lists are valid; unsupported or malformed fragments invalidate that operand.
- Each result region provides typed geometry, membership derived from its contributor references, and **all** covering fragment IDs qualified by operand. The same row view works for unsaved and saved results. Both return the complete typed rows needed for the documented view-only filters; the filter state is not a save constraint and does not change stored geometry. Captured interpretation, contributor identity and material assertion context are part of the inspected result, not replaceable at save time.
- Use `401` for missing/invalid identity and non-disclosing `404` for unknown or inaccessible result/attempt references. Look up save attempts within the authenticated actor's own scope; do not distinguish another actor's attempt from an unknown one or query foreign records to improve a diagnostic. For the caller's own expired or superseded unsaved comparison, report a non-success that requires rerunning compare without disclosing any other actor's state. Distinguish invalid input, unsupported semantics, incompatible operands, incomplete exact evaluation and attempt conflicts with stable codes in the existing error envelope. None returns a successful empty comparison.

Minimal request example (the full acceptance fixture remains in the OpenSpec scenarios):

```json
{
  "a": {
    "label": "Synthetic A",
    "fragments": [{
      "id": "A1",
      "source": {"start": "192.0.2.10", "end": "192.0.2.10"},
      "destination": {"start": "198.51.100.10", "end": "198.51.100.10"},
      "traffic": {
        "kind": "tcp",
        "sourcePorts": {"start": 50000, "end": 50000},
        "destinationPorts": {"start": 80, "end": 82}
      }
    }]
  },
  "b": {"label": "Empty B", "fragments": []}
}
```

This returns A1 coverage in Only A and empty Both / Only B groups. Malformed input does not return this shape as a successful comparison.

### Bind save to the inspected comparison

Use one transient server-controlled comparison per authenticated pilot operator in the local process. A successful new comparison replaces that slot; invalid or incomplete comparisons do not. Before replacing unsaved results, the view applies its existing save/cancel/discard choice. The transient ID is opaque and checked under current actor authority. Save takes the exact verified object from that slot, not client-supplied geometry, fresh inputs, or re-evaluation. If the slot has gone away (including a process restart), fail explicitly and ask the operator to compare again. This is not a durable draft store or a shared cache. Do not preserve an unbounded history of temporary values.

`attemptId` is scoped to the actor. On an authorized retry, resolve an already committed attempt before looking for the transient comparison, which may no longer exist. Bind the identity to the original comparison ID and name; reuse with a different intent is a conflict, not a second result. The success record, immutable result and required evidence commit together. A lost response after commit can therefore be resolved even after the transient comparison expires.

## Keep save recovery small

A save attempt has one opaque request identity. For that attempt, the browser checks or retries using the same identity; the server returns the already saved reference if it committed. If it cannot yet establish an outcome, show an unresolved status instead of guessing that nothing was saved. For an attempt the browser locally knows it submitted, an indistinguishable `404` on status lookup means unresolved (the request might not have arrived yet), not confirmed failure. Retry with the same identity and intent. Atomically claim and commit that caller-scoped identity so an original request and overlapping retry cannot create two results; no extra registration endpoint. A deliberate new save gets a new identity even with the same name. No background job, autosave, durable draft store or separate recovery screen is needed.

Keep the result and mandatory named-save evidence in one SQLite transaction. If that evidence cannot be written, roll back and do not claim success. A lost response after a commit is resolved by the original attempt identity. If the atomicity invariant is ever violated, do not report ordinary success or non-retention; report the anomaly for authorized reconciliation under SR-CW-112. No separate audit subsystem is introduced.

## API pilot defaults

The API uses semantic version `ipv4-traffic-v1`. Each operand can carry a text `assertionContext` and an `interpretation` identifier, which defaults to the semantic version. The protocol-only `ipProtocol` field admits IP protocol numbers 1, 2, 4, 6, 17, 41, 47, 50, 51 and 89. TCP and UDP use typed port coordinates in result sectors and retain the original selectors in the captured operands. Region membership is `onlyA`, `both`, or `onlyB`, with contributors scoped by `a` or `b`.

The exact evaluation admits up to 128 fragments per operand and guards at 4,096 regions, 32,768 emitted contributor references, and 250,000 active-fragment visits across the scoped sweep. The API tests exercise 4,096 sectors with four contributors each and an explicit refusal when a larger fixture crosses the region guard. These are local pilot bounds.

Save-attempt lookup returns `committed` with `resultId`, `notRetained` for a recorded stale comparison, or `accountabilityIncomplete` for an actor-scoped result and evidence mismatch. A 404 for a known submitted attempt remains unresolved. A request rolled back before commit returns `SAVE_NOT_RETAINED`; an indeterminate persistence response uses `SAVE_UNRESOLVED` and the same attempt identity for recovery.

## Verification

Use the [OpenSpec scenarios](../../openspec/changes/add-workbench-comparison-pilot/specs/workbench-comparison/spec.md) as the exactness examples, API tests for scoped authority, save/rejection evidence and saved retrieval, and one REAL Playwright path on test SQLite. Report unrun checks and actual desktop review status separately. The [view contract](../ux/workbench-comparison.md) owns presentation.

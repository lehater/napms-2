# REAL Workbench comparison view

**Status: PROPOSED.** One specialized workspace under the existing REAL shell, not a new navigation hierarchy. It is justified by comparison of two inputs and inspection of a derived result in place. Follow [REAL UI conformance](real-ui-conformance.md) and [the comparison design](../architecture/workbench-comparison.md). No production mock route or separate UI stack.

- Keep A and B visible with their labels and assertion context. Use the supported normalized-input mechanism; no pretend import or catalogue controls.
- Show a result summary and one table with views for **Only A**, **Both**, and **Only B**. Label counts as regions, not rules or traffic volumes. Keep addresses, protocol and applicable ports legible; distinguish non-applicable fields from unrestricted values. In row details show attributable A/B fragments and their available context without relying on color.
- Differentiate no result yet, computing, a valid empty group, unsupported or invalid input, and evaluation failure. An inaccessible result must not reveal hidden data. Show actionable errors; preserve entered inputs when safe. If switching inputs would discard an unsaved comparison, offer save, cancel or explicit discard. Clearly distinguish unsaved from saved.
- Offer explicit **Save result**, and a way to open a saved result by its stable reference. Show the saved result and its construction-time membership, not a fresh comparison. If the save response is lost, let the operator check or retry the same attempt from this screen. Open the existing result when confirmed saved; otherwise distinguish a confirmed failure from an unresolved outcome. No separate recovery screen. No cross-actor sharing, catalogue edit, device action or automatic saving.

## Acceptance

Use the same comparison view for the early render and the integrated pilot. Test data may populate the isolated test backend, never the REAL client. Review a populated render with long labels and ranges, an empty group, invalid input and keyboard use. Also exercise a lost save response after commit and reopen by checking the original attempt. The owner should be able to find a difference, explain it using source evidence, save, and reopen without a guided click sequence. Record actual desktop review evidence in the PR and leave UI review PENDING until someone reviews the running view.

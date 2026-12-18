# REAL Workbench comparison view

**Status: PROPOSED.** One specialized workspace under the existing REAL shell, not a new navigation hierarchy. It is justified by comparison of two inputs and inspection of a derived result in place. Follow [REAL UI conformance](real-ui-conformance.md) and [the comparison design](../architecture/workbench-comparison.md). No production mock route or separate UI stack.

- Keep A and B visible with their labels and assertion context. Use two clearly labelled normalized-JSON inputs, with an example accessible from the task or test documentation. No vendor-format upload, source registry or catalogue controls. After a successful comparison, the operator can inspect or save without resubmitting JSON.
- Show a result summary and one table with views for **Only A**, **Both**, and **Only B**. Label counts as regions, not rules or traffic volumes. Keep addresses, protocol and applicable ports legible; distinguish non-applicable fields from unrestricted values. In row details show attributable A/B fragments and their available context without relying on color.
- Differentiate no result yet, computing, a valid empty group, unsupported or invalid input, and evaluation failure. An inaccessible result must not reveal hidden data. Show actionable errors; preserve entered inputs when safe. If switching inputs would discard an unsaved comparison, offer save, cancel or explicit discard. Clearly distinguish unsaved from saved.
- Offer explicit **Save result**, and a way to open a saved result by its stable reference. Show the saved result and its construction-time membership, not a fresh comparison. If the save response is lost, let the operator check or retry the same attempt from this screen. Open the existing result when confirmed saved; otherwise distinguish a confirmed failure from an unresolved outcome. No separate recovery screen. No cross-actor sharing, catalogue edit, device action or automatic saving.

## Desktop composition

```text
Workbench / Compare communication sets
A · label / input                 B · label / input
                         Compare
Only A (regions)      Both (regions)      Only B (regions)
Source       Destination       Protocol / ports       Membership
…           …                 …                      A1 / B1 · Inspect
                                                      Save result
```

The two inputs stay identifiable when inspecting results. The group switch changes the result view, not the comparison. Put membership evidence in the selected row's detail or an adjacent panel, not in two parallel rule tables. The summary and row count are explicitly region counts. After save, show a stable local link to the saved result and use the same result layout on reload; an artifact library is out of this pilot.

## Early owner walkthrough (not REAL UI acceptance)

Use the synthetic four-fragment TCP comparison witness in the OpenSpec examples (destination ports 80–83 and the separate common 443 row). Ask the operator to identify the destination port present only in B, identify which original B fragment explains it, and point out how they would retain the result. Do not explain how to navigate before the attempt. A static design preview can expose label, layout and provenance misunderstandings; it cannot establish that controls work, keyboard interaction is usable, or saving works. Record owner observations only after an actual walkthrough, then proceed to the real-backend browser acceptance.

## Acceptance

Use the same comparison view for the early render and the integrated pilot. Test data may populate the isolated test backend, never the REAL client. Review a populated render with long labels and ranges, an empty group, invalid input and keyboard use. Also exercise a lost save response after commit and reopen by checking the original attempt. The owner should be able to find a difference, explain it using source evidence, save, and reopen without a guided click sequence. Record actual desktop review evidence in the PR and leave UI review PENDING until someone reviews the running view.

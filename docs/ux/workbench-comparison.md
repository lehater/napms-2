# REAL Workbench comparison view

**Status: PROPOSED.** One specialized workspace under the existing REAL shell, not a new navigation hierarchy. It is justified by comparison of two inputs and inspection of a derived result in place. Follow [REAL UI conformance](real-ui-conformance.md) and [the comparison design](../architecture/workbench-comparison.md). No production mock route or separate UI stack.

- Keep A and B visible with their labels and assertion context. Use two clearly labelled normalized-JSON inputs, with an example accessible from the task or test documentation. No vendor-format upload, source registry or catalogue controls. After a successful comparison, the operator can inspect or save without resubmitting JSON.
- Use a compact, neutral comparison table, like a diff of the **computed sectors**, not of ordered source rows. Fixed primary columns in this order: protocol, source address/range, source port/range, destination address/range, destination port/range. Then show A/B membership, source-fragment references and any detail action. Each row displays all five semantic coordinates; do not move a common protocol or port into the heading as a substitute. Keep unavailable parameters distinct from unrestricted values. Use compact but legible type, aligned numeric cells, restrained separators and text or marks for membership rather than colored cards or badges. Label counts as sectors.
- Differentiate no result yet, computing, a valid empty group, unsupported or invalid input, and evaluation failure. An inaccessible result must not reveal hidden data. Show actionable errors; preserve entered inputs when safe. If switching inputs would discard an unsaved comparison, offer save, cancel or explicit discard. Clearly distinguish unsaved from saved.
- Offer explicit **Save result**, and a way to open a saved result by its stable reference. Show the saved result and its construction-time membership, not a fresh comparison. If the save response is lost, let the operator check or retry the same attempt from this screen. Open the existing result when confirmed saved; otherwise distinguish a confirmed failure from an unresolved outcome. No separate recovery screen. No cross-actor sharing, catalogue edit, device action or automatic saving.

## Result view filters

Offer a group switch (All / Only A / Both / Only B) and one filter for each of the five typed coordinates. Protocol is exact; an address/port filter matches a sector whose corresponding range contains the supplied point or intersects the supplied interval. Combine active filters with AND on the **same sector**, without clipping it. An inapplicable coordinate never matches a port filter. Invalid input is distinguishable from no matches. Show visible versus total sector counts and allow clearing the filters.

This is a view of the complete result provided by the REAL API, not a source search or another calculation. Do not offer fields or filtering beyond the typed data the API supplies; never pretend to filter an incomplete result. A filtered view does not change A/B membership or which comparison is saved. Partial-result saving, server-side search across artifacts and additional pagination are not in this slice.

## Desktop composition

```text
Workbench / Compare communication sets
A · label / input                 B · label / input
                         Compare
All | Only A | Both | Only B      Visible / total sectors
Protocol | Source | Src port | Destination | Dst port      [Clear filters]
Protocol | Source | Src port | Destination | Dst port | A | B | Source lines
TCP      | …      | …        | …           | …        | ✓ | ✓ | A1 / B1
                                                      Save result
```

The two inputs stay identifiable when inspecting results. The group switch changes the result view, not the comparison. Put membership evidence in the selected row's detail or an adjacent panel, not in two parallel rule tables. The summary and row count are explicitly region counts. After save, show a stable local link to the saved result and use the same result layout on reload; an artifact library is out of this pilot.

## Early owner walkthrough (not REAL UI acceptance)

Use the synthetic four-fragment TCP comparison witness in the OpenSpec examples (destination ports 80–83 and the separate common 443 row). Ask the operator to identify the destination port present only in B, identify which original B fragment explains it, and point out how they would retain the result. Do not explain how to navigate before the attempt. A static design preview can expose label, layout and provenance misunderstandings; it cannot establish that controls work, keyboard interaction is usable, or saving works. Record owner observations only after an actual walkthrough, then proceed to the real-backend browser acceptance.

## Owner feedback on the first static preview

The first preview led with decorative group cards and omitted common protocol/source-port values from each row. The owner requested a denser, neutral, diff-like table, all five communication fields first, and field filters. The revised proposal incorporates those changes. This is design feedback, not validated browser interaction or owner acceptance of the full pilot.

## Acceptance

Use the same comparison view for the early render and the integrated pilot. Test data may populate the isolated test backend, never the REAL client. Review a populated render with long labels and ranges, all five primary values shown per row, a combined coordinate filter, an empty filtered view, invalid filter input, and keyboard use. Also exercise a lost save response after commit and reopen by checking the original attempt. The owner should be able to find a difference, explain it using source evidence, save, and reopen without a guided click sequence. Record actual desktop review evidence in the PR and leave UI review PENDING until someone reviews the running view.

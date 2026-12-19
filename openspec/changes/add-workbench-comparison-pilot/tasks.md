# Implementation tasks

## 0. Pre-implementation decision

- [x] 0.1 Complete Roadmap D2: verify the overlay, global atoms and scoped atoms against the finite oracle, including overlapping contributors and a dense case. See the [experiment evidence](../../../docs/system/research/communication-set-algebra.md#14-decision-refinement-recursively-scoped-atoms-2026-12-18).
- [x] 0.2 Record the proposed representation and no-dependency decision in the linked architecture.
- [x] 0.3 Converge with D1 interaction evidence, batch-review the completed package including D2, and use the established Issue admission process before API implementation.

## 1. Technical checkpoint

- [x] 1.1 Implement typed admission and exact comparison; verify the spec examples, operand reversal and a dense synthetic case.
- [x] 1.2 Implement the documented Workbench compare, save, save-status and retrieval routes through the existing local runtime; test atomic retention, operator-only result and save-status access, attributable save and authority-rejection evidence, stale save and assertion-context verification, rollback on mandatory evidence failure, and empty versus failure. Verify transient replacement/restart, retry before arrival, concurrent retry and retry after commit, conflict on reusing an attempt for another intent, and that another actor cannot open the result or recover its save attempt.
- [x] 1.3 Verify the API journey and review exactness and source membership before advancing to UI integration.

## 2. First pilot

- [x] 2.1 Render the comparison view using reusable REAL components and test-backend data; review the populated desktop view, empty/error states, long labels, full coordinate visibility, combined result-only filters and keyboard use.
- [x] 2.2 Complete the save/reopen journey and add REAL Playwright checks with isolated test SQLite, including a lost save response after commit and reopening the same result via the original attempt.
- [ ] 2.3 Record technical evidence and the actual UI review on the PR, then obtain owner acceptance through the established process.

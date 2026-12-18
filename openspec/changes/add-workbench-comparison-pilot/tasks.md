# Implementation tasks

## 0. Pre-implementation decision

- [ ] 0.1 Complete Roadmap D2 in an isolated checkout: verify an exact interval-partition candidate against an independent finite oracle, including overlapping contributors and a dense case. Record measured materialization and non-success behavior.
- [ ] 0.2 Record the selected representation and any justified dependency in the linked architecture. If evidence is insufficient, surface the open trade-off; do not admit the API task. Then batch-review the completed documentation and use the established Issue admission process.

## 1. Technical checkpoint

- [ ] 1.1 Implement typed admission and exact comparison; verify the spec examples, operand reversal and a dense synthetic case.
- [ ] 1.2 Implement the documented Workbench compare, save, save-status and retrieval routes through the existing local runtime; test atomic retention, operator-only result and save-status access, attributable save and authority-rejection evidence, stale save and assertion-context verification, rollback on mandatory evidence failure, and empty versus failure. Verify transient replacement/restart, retry after commit, conflict on reusing an attempt for another intent, and that another actor cannot open the result or recover its save attempt.
- [ ] 1.3 Verify the API journey and review exactness and source membership before advancing to UI integration.

## 2. First pilot

- [ ] 2.1 Render the comparison view using reusable REAL components and test-backend data; review the populated desktop view, empty/error states, long labels and keyboard use.
- [ ] 2.2 Complete the save/reopen journey and add REAL Playwright checks with isolated test SQLite, including a lost save response after commit and reopening the same result via the original attempt.
- [ ] 2.3 Record technical evidence and the actual UI review on the PR, then obtain owner acceptance through the established process.

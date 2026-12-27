# Tasks

## 1. Honor the permanent mute label

- [x] 1.1 Let the `alert_issue` builder in `tests/publication_support.py` give
  an issue labels, `omnipack-alert` alone by default, in the listing's shape (a
  list of objects with a `name`). Verify `tests/test_alerts.py` still passes.
- [x] 1.2 Add one parametrized test to `tests/test_alerts.py`: a closed issue
  carrying `permanent-mute` gets no write and no replacement issue, when its
  finding is raised after a completed closure and when it clears after a
  not-planned closure. The other two combinations are already silent without the
  label and have their own tests. Verify both rows fail before 1.4.
- [x] 1.3 Cover an open issue carrying the label: a run that clears its finding
  closes it as completed. Prefer a row in or a stronger assertion on the
  existing closing test. Verify it fails if the skip in 1.4 ignores whether the
  issue is open.
- [x] 1.4 In `scripts/alerts.py`, read each listed issue's labels and have
  `reconcile` skip closed issues carrying `permanent-mute` both when raising
  and when clearing. Verify the tests from 1.2 and 1.3 pass.
- [x] 1.5 Update "Muting an issue" in `docs/alerts.md`, and the "Reopens"
  bullet that it qualifies: how to mute permanently (close, then add the
  label), how to undo it, that it covers only that issue's key, and the
  one-time `gh label create permanent-mute` command. Verify the text against
  the modified requirement.

## 2. Integration checks

- [x] 2.1 Run the lint, type check and full test recipes in the `justfile`,
  including the recipe that runs the alert tests on the older Python the
  workflow scripts support. Verify all pass.

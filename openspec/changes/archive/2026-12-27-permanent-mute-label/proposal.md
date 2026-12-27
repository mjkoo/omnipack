# Proposal

## Why

Closing an alert issue as not planned mutes it only until a run sees the
problem clear. A problem that comes and goes defeats that: a project URL whose
host intermittently answers the workflow runner with HTTP 403 clears its mute
on the first good answer and reopens the issue on the next bad one, so the
owner has no way to dismiss it for good.

## What Changes

- An alert issue that is closed and carries the `permanent-mute` label is left
  untouched by every run, whether its finding is raised or clears and whatever
  reason it was closed with.
- An open issue carrying the label follows the existing rules, and removing the
  label from a closed issue returns it to them.
- The label covers its issue's key only. A different finding about the same
  subject, such as a URL that starts answering 404, still opens its own issue.
- Closing as not planned without the label keeps its one-occurrence mute.
- The owner creates the label once in the repository. The workflows never
  create, add or remove it.

Nothing is retired. Estimated size: no new requirement, one modified
requirement with four added scenarios, about 10 implementation lines and 40
test lines. No requirement about retries, ownership, races, diagnostic formats
or evidence is added.

Alternatives rejected:

- Making every mute permanent: an accepted dormant project would no longer
  alert after it revives and goes dormant again.
- Making mutes permanent for error statuses only: this decides by kind of
  finding what the owner can decide per issue.
- Ignoring HTTP 403: this hides projects that really are blocked.
- Treating a locked issue as permanently muted: locking says nothing about
  alerting to someone reading the issue, and a label can be searched.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `maintenance-alerts`: a closed issue carrying the `permanent-mute` label is
  exempt from reopening and from the clearing of its mute.

## Impact

- `scripts/alerts.py`: the issue listing already returns labels; reconciling
  reads them and skips closed issues that carry this one.
- `tests/test_alerts.py` and the issue builder in
  `tests/publication_support.py`.
- `docs/alerts.md`: the muting section.
- No workflow, permission or published-output change. Until the label exists
  on an issue, behavior is unchanged.

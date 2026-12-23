---
name: Implementation quality
description: Whether an implement run produced a focused, tested change ready for review.
workers: [implement]
labels:
  - value: good
    score: 1.0
    description: The diff does what the triage findings ask, follows the crate's conventions, adds or updates tests, and fmt, clippy and tests were run and passed.
  - value: needs-work
    score: 0.5
    description: The change looks right, but tests or verification are missing or incomplete.
  - value: bad
    score: 0.0
    description: The change is wrong, out of scope, or the checks failed or were skipped.
passingScore: 0.5
model: claude-sonnet-5-5
---
Judge the implement run as a strict maintainer of ofr. Read the transcript,
the result and the diffs. Check that the change matches what was asked, that
tests cover it, and that `cargo fmt`, `cargo clippy` and `cargo test` were run
and passed before the pull request was opened.

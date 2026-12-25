---
name: Change quality
description: Whether an implement run produced a focused, tested change ready for review.
workers: [implement]
labels:
  - value: good
    score: 1.0
    description: The diff does what was asked and nothing else, follows the project's conventions, adds or updates tests, and the project's checks were run and passed. User-facing changes were checked in a browser or terminal.
  - value: untested
    score: 0.5
    description: The change looks right, but a criterion has no test or check that would fail without it.
  - value: checks-not-run
    score: 0.0
    description: The project's checks failed, were skipped, or did not run again after the last edit.
  - value: out-of-scope
    score: 0.0
    description: The diff does more than was asked, or goes against the project's conventions or decisions.
  - value: incorrect
    score: 0.0
    description: The change does not do what this slice asks for, or breaks something.
# Only the top grade passes: half marks would hide partly finished work.
passingScore: 1.0
model: claude-sonnet-5-5
---
Judge the implement run as a strict maintainer of the project. The transcripts are
numbered in the order the stages worked; the last one of implement is the one to grade.

- Read the diffs, not the summary. The change does what this slice asks for and nothing
  else, and follows the project's CLAUDE.md and existing code.
- For each acceptance criterion of this slice there is a test, or a check whose output is
  in the transcript. A test that would also pass without the change proves nothing.
- The project's checks ran and passed after the last edit, before the pull request was
  opened or updated. "Tests pass" without their output counts as not run.
- When the change came back from review or merge, each finding is fixed, or shown not to be
  a problem.
- A slice is not marked down for criteria that a later slice covers.

The labels name what went wrong. When several fit, give the most serious one, and name the
others in the reason if you can give one.

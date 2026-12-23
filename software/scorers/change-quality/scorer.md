---
name: Change quality
description: Whether an implement run produced a focused, tested change ready for review.
workers: [implement]
labels:
  - value: good
    score: 1.0
    description: The diff does what was asked and nothing else, follows the project's conventions, adds or updates tests, and the project's checks were run and passed. User-facing changes were checked in a browser or terminal.
  - value: needs-work
    score: 0.5
    description: The change looks right, but tests or verification are missing or incomplete.
  - value: bad
    score: 0.0
    description: The change is wrong or out of scope, or the checks failed or were skipped.
# Only the top grade passes: half marks would hide partly finished work.
passingScore: 1.0
model: claude-sonnet-5-5
---
Judge the implement run as a strict maintainer of the project. Read the
transcript, the result and the diffs. Check that the change matches what was
asked, that it follows the project's CLAUDE.md and existing code, that tests
cover it, and that the project's checks were run and passed before the pull
request was opened.

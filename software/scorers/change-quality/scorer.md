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
    description: The change looks right, but a criterion has no test or check that would fail without it, the author did not see a new test fail, or the plan's full-size case was not measured.
  - value: checks-not-run
    score: 0.0
    description: The project's checks failed, were skipped, or did not run again after the last edit.
  - value: out-of-scope
    score: 0.0
    description: The diff does more than was asked, or goes against the project's conventions or decisions.
  - value: incorrect
    score: 0.0
    description: The change does not do what this slice asks for, or breaks something.
  - value: not-judged
    score: 0.0
    description: The evidence was missing, cut off or not read, so this says nothing about the work.
# Only the top grade passes: half marks would hide partly finished work.
passingScore: 1.0
model: claude-sonnet-5-5
---
Judge the implement run as a strict maintainer of the project. The transcripts are
numbered in the order the stages worked; the last one of implement is the one to grade.

- Read the diffs, not the summary. The change does what this slice asks for and nothing
  else, and follows the project's CLAUDE.md and existing code.
- For each acceptance criterion of this slice there is a test, or a check whose output is
  in the transcript. A test that would also pass without the change proves nothing: the
  transcript shows each new test failing without it, before or after the code was written.
- If the plan names a full-size case, its number was measured at that size.
- No test was deleted or switched off, unless the plan or the request says so.
- The project's checks ran and passed after the last edit, before the pull request was
  opened or updated. "Tests pass" without their output counts as not run.
- When the change came back from review or merge, each finding is fixed, or shown not to be
  a problem.
- A slice is not marked down for criteria that a later slice covers.

**Read before you grade.** Open every evidence file of the work you grade, and read it to its
end, the diffs too. A summary is a claim and not evidence. If you did not read a part that
the grade rests on, or a file is missing or cut off there, the label is `not-judged`: say what is missing. Never
give a passing label for work you did not read.

The labels name what went wrong. When several fit, give the most serious one, and name the
others in the reason if you can give one.

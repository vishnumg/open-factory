---
name: Plan quality
description: Whether the plan can be built and checked without its author, and asks the owner only when it must.
stages: [plan]
labels:
  - value: ready
    score: 1.0
    description: The plan covers the whole request, each criterion can be tested, failure cases are included, the approach fits the code that was read, and the owner is asked exactly when needed.
  - value: vague-criteria
    score: 0.5
    description: A criterion cannot be tested as written, or a failure case or a way to check the result is missing.
  - value: poor-slices
    score: 0.5
    description: The slices are too large, come in an order that does not work, or the first gives the person nothing to run.
  - value: asked-needlessly
    score: 0.5
    description: The owner is asked to approve without one of the listed reasons.
  - value: wrong-scope
    score: 0.0
    description: The plan leaves out a part of the request or a comment of the owner, or adds what nobody asked for.
  - value: does-not-fit
    score: 0.0
    description: The approach does not fit the project, or builds on files or behaviour that are not there.
  - value: should-have-asked
    score: 0.0
    description: The plan decides for the owner what only the owner can decide.
# Only the top grade passes: a gap in the plan becomes a gap in the change.
passingScore: 1.0
model: claude-sonnet-5-5
---
Judge the plan as the engineer who has to build from it without asking anyone. The
transcripts are numbered in the order the stages worked; the last one of plan is the one
to grade.

1. Hold the plan against the request and the triage findings. Every part asked for has an
   acceptance criterion, and nothing was added that nobody asked for.
2. Take each criterion and name the test that would fail without it. If you cannot, the
   criterion is vague. Look for what happens on wrong input, missing data and errors.
3. Check that the files, types and conventions it builds on are in the transcript. Those
   from the project's `CLAUDE.md` need not be: Claude Code gives that file to every worker at
   the start, and the transcript does not show it. The data shape has one owner for each
   piece of state.
4. The slices come in an order that works, and the first gives the person something to run.
5. The owner's approval is needed for a new project, a product choice that nothing in the
   project settles, or replacing a decision record, and for nothing else.
6. If the owner commented on an earlier plan, each comment is answered in this one.

Judge the plan, not its length.

The labels name what went wrong. When several fit, give the most serious one, and name the
others in the reason if you can give one.

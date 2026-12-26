---
name: Task outcome
description: Whether the requester got everything they asked for, and was told so truthfully.
scopeMode: task
labels:
  - value: delivered
    score: 1.0
    description: Every part of the request is met by a merged change or an answer, the final reply says so plainly and truthfully with links, and the requester did not have to ask for anything twice.
  - value: asked-twice
    score: 0.5
    description: The requester got everything in the end, but had to ask again for something they had asked for before.
  - value: unclear-reply
    score: 0.5
    description: Everything was done, but the reply leaves the requester unsure of the outcome or of what was not checked.
  - value: part-missing
    score: 0.0
    description: A part of the request is missing or was changed.
  - value: untrue-reply
    score: 0.0
    description: The reply claims something that was not done or not checked.
  - value: missed
    score: 0.0
    description: The task did not deliver what was asked.
  - value: not-judged
    score: 0.0
    description: The evidence was missing, cut off or not read, so this says nothing about the work.
# Only the top grade passes: half marks would hide partly finished work.
passingScore: 1.0
model: claude-sonnet-5-5
---
Judge the whole task from the requester's side. List everything they asked for, also in
later messages. Then look in the transcripts for what was merged or answered, and compare
that with what the final reply told them.

- A part that was left out is missing, also when a worker explains why.
- Go by what the checks and the merge printed, not by what a worker says about its own work.
- A pull request that waits for a person to merge it, because GitHub asks for one, counts as
  delivered when the reply says so first.
- For a question, check the answer against the files the worker read.
- For a request that was too unclear to act on, the reply is `delivered` when it says
  exactly what is missing.

An improvement round is `delivered` when it ended with a compared change or with a plain
reason for ending early, and `missed` when it broke off or judged a change without a
comparison.

**Read before you grade.** Open every evidence file of the work you grade, and read it to its
end, the diffs too. A summary is a claim and not evidence. If you did not read a part that
the grade rests on, or a file is missing or cut off there, the label is `not-judged`: say what is missing. Never
give a passing label for work you did not read.

The labels name what went wrong. When several fit, give the most serious one, and name the
others in the reason if you can give one.

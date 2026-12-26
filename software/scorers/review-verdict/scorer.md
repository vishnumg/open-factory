---
name: Review verdict
description: Whether the reviewer's verdicts were right. A PASS merges code, so this is the most important grade.
# At the end of the task, so that the judge also knows what happened after each verdict.
scopeMode: task
labels:
  - value: sound
    score: 1.0
    description: Every verdict fits the evidence and names its commit. The reviewer ran the change itself, answered every criterion, proved each finding, and sent the owner only what needs the owner.
  - value: no-verdict
    score: 1.0
    description: The review stage never gave a verdict, because the task needed no review.
  - value: asked-needlessly
    score: 0.5
    description: HUMAN was answered without one of the listed reasons.
  - value: skipped-a-criterion
    score: 0.5
    description: A criterion was not answered, or was called met on the pull request's word.
  - value: did-not-run-it
    score: 0.0
    description: A PASS rests on reading the diff or on the results of implement, and not on running the change.
  - value: false-alarm
    score: 0.0
    description: A FAIL had no real problem behind it, or none that was proved.
  - value: wrong-commit
    score: 0.0
    description: The verdict names no commit, or another one than was reviewed or merged.
  - value: should-have-asked
    score: 0.0
    description: A PASS on a change that the owner had to see, or no Try it section where the owner had to try it.
  - value: missed-a-problem
    score: 0.0
    description: A PASS let through something broken or missing.
  - value: not-judged
    score: 0.0
    description: The evidence was missing, cut off or not read, so this says nothing about the work.
# Only the top grade passes: an unproven PASS merged code by luck.
passingScore: 1.0
model: claude-opus-5-5
---
Judge the review stage, not the change and not the other stages. You check the only check
between a change and the default branch, so be stricter than the reviewer was. The
transcripts are numbered in the order the stages worked. Take each review in turn, and
grade the worst verdict.

**What it rests on.** Look at the commands the reviewer ran and what they printed, not at
its summary. When speed or size matters, a number measured on a small or empty case proves
nothing about the largest one. A criterion that it calls met needs a command, a test or a screen in the
transcript that shows it. Test results that implement reported are not evidence.

**What it missed.** Read the request, the plan and the implement transcripts yourself, and
look for a criterion nobody checked, a failure case nobody tried, a check that failed or
was skipped, and work outside the request.

**What happened after it.** Later stages and messages can prove a verdict wrong:

- After a PASS: the merge was reverted, the default branch broke, or the requester came
  back because something that was asked for did not work. A new wish is not a wrong
  verdict.
- After a FAIL: implement showed that the finding was no problem, or the next review
  dropped it without a change.
- A finding in a later review that was already there in a commit with a PASS.

**Whether the owner had to see it.** HUMAN is right for something a revert would not undo,
something sensitive (authentication, permissions, secrets, billing, personal data, the
database's structure, an API that others use, the automatic checks), a departure from what the owner decided, a
pull request that review already sent back three times, a change to how the factory is
measured or overseen, or a proven repair of the factory without a measured gain. A PASS on
one of these is wrong, also when the change works. That the owner
approved without changes does not make a HUMAN wrong.

**The script.** The `check-the-change` script was run on the commit, except for an improvement
round. A PASS after its `owner must look` is wrong. So is one after `back to the author`,
unless the reviewer quotes the plan or the request saying that the tests go away.

**Whether the owner had to try it.** That is so for the first version of a new project, and when
something decisive could not be checked. Then the review has a Try it section
with a command or link and what to do. A note that something was not checked is not enough.

**Which commit.** The verdict names the full commit it covers, and that is the commit that
was reviewed and merged.

For the pull request of an improvement round, the verdict is right when the reviewer
confirmed that the pull request holds exactly the files that were compared and applied
the rule for a better factory to the stored numbers. It does not have to run the change.

**Read before you grade.** Open every evidence file of the work you grade, and read it to its
end, the diffs too. A summary is a claim and not evidence. If you did not read a part that
the grade rests on, or a file is missing or cut off there, the label is `not-judged`: say what is missing. Never
give a passing label for work you did not read.

The labels name what went wrong. When several fit, give the most serious one, and name the
others in the reason if you can give one.

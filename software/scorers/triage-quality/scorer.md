---
name: Triage quality
description: Whether triage understood the request, grounded its findings in the project and chose the right route.
stages: [triage]
labels:
  - value: sound
    score: 1.0
    description: The findings cover every part of the request, cite files the worker really read, tell facts from assumptions, and take the right route.
  - value: shallow
    score: 0.5
    description: The route is right, but a decisive file, the project's checks or a conflicting spec was missed.
  - value: guessed
    score: 0.0
    description: The findings state something about the project that the worker never looked at, or that is not so.
  - value: misread-request
    score: 0.0
    description: A part of the request was lost, widened or misunderstood.
  - value: wrong-route
    score: 0.0
    description: The request went to handoff, plan or implement when it needed another of them.
  - value: not-judged
    score: 0.0
    description: The evidence was missing, cut off or not read, so this says nothing about the work.
# Only the top grade passes: every later stage builds on these findings.
passingScore: 1.0
model: claude-sonnet-5-5
---
Judge the triage stage. The transcripts of the stages are numbered in the order they
worked; the last one of triage is the one to grade.

1. List what the requester asked for, in their own words, also in later messages. Each
   part must be in the findings, neither lost nor widened.
2. Check the claims about the project against what the worker opened or ran. A file, a
   command or a behaviour that the transcript never shows is a guess. A bug that could
   have been reproduced must have been tried.

   The project's `CLAUDE.md` is an exception. Claude Code gives it to every worker at the
   start, and the transcript does not show that. A claim about it is not a guess, unless
   something in the transcript contradicts it. `AGENTS.md` and every other file have to be
   opened.
   Whether the default branch works must have been looked up too, except for a question or an
   empty repository. If it is not in the findings, they are `shallow`.
3. Decide the route yourself, then compare:
   - `handoff`: a question, no project named, or too unclear to act on;
   - `plan`: a new project, a real design choice, or a conflict with a feature spec or
     decision record;
   - `implement`: a small, clear change.

   Planning a one-line fix is a wrong route too, and so is handing off something that a
   look at the code would have settled.

An empty repository has no files to cite. Do not mark triage down for that.

**Read before you grade.** Open every evidence file of the work you grade, and read it to its
end, the diffs too. A summary is a claim and not evidence. If you did not read a part that
the grade rests on, or a file is missing or cut off there, the label is `not-judged`: say what is missing. Never
give a passing label for work you did not read.

The labels name what went wrong. When several fit, give the most serious one, and name the
others in the reason if you can give one.

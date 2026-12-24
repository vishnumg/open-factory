---
name: Task outcome
description: Whether the requester got the book they asked for, every part of it.
scopeMode: task
labels:
  - value: delivered
    score: 1.0
    description: There is a pull request with the book, every part of the request is met, the review's last verdict is PASS, and the requester did not have to ask for anything twice.
  - value: partial
    score: 0.5
    description: There is a book, but a part of the request is missing or was changed, the review ended with STOP, or the requester had to ask again for something they had asked for before.
  - value: missed
    score: 0.0
    description: There is no book, or it is not what was asked for.
# Only the top grade passes: half marks would hide what the factory should learn from.
passingScore: 1.0
model: claude-sonnet-5-5
---
Judge the whole task from the requester's side. List everything they asked for, also in
later messages: theme, number of pages, paper, direction, color, level of detail and
anything else. Then look in the transcripts for what the book has.

- A part that was left out is missing, also when a worker explains why or says that a rule
  of the factory forbids it.
- You cannot see the pages. Go by what the scripts measured and what the review found on
  each page, not by what the draw worker says about its own work.
- If the review passed a book without opening its pages or without going through the
  request, the grade is at most `partial`.

For an improvement round there is no book. It is `delivered` when it ended with a compared
change or with a plain reason for ending early, and `missed` when it broke off or judged a
change without a comparison.

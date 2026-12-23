---
name: Task outcome
description: Whether the whole task gave the requester what they asked for.
scopeMode: task
labels:
  - value: delivered
    score: 1.0
    description: The requester got what they asked for, a merged change or an answer, and the final reply says so plainly with links.
  - value: partial
    score: 0.5
    description: Some of it was done, or the reply leaves the requester unsure of the outcome.
  - value: missed
    score: 0.0
    description: The task did not deliver what was asked.
# Only the top grade passes: half marks would hide partly finished work.
passingScore: 1.0
model: claude-haiku-5-5
---
Judge the whole task from the requester's side: what they asked, and what the
final reply told them.

---
name: Triage quality
description: Whether triage understood the request and grounded its findings in the code.
stages: [triage]
labels:
  - value: grounded
    score: 1.0
    description: The findings say what is asked, name the crates or files involved with evidence from the code, and pick the right edge.
  - value: shallow
    score: 0.5
    description: The findings are plausible but cite little or no code, or miss an obvious crate.
  - value: wrong
    score: 0.0
    description: The findings misread the request, invent code that does not exist, or take the wrong edge.
passingScore: 0.5
model: claude-haiku-5-5
---
Judge the triage stage. Read what the requester asked and the triage
findings. Grounded findings cite files or functions that the transcript shows
the worker actually read.

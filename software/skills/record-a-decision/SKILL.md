---
name: record-a-decision
description: When a choice needs an architecture decision record, and its format. Use when planning or building something that is costly to reverse or would surprise the next worker, and when reviewing one.
---
# Record a decision

An architecture decision record (ADR) keeps one lasting choice and its reasons,
so that nobody undoes it by accident or argues it again. It lives in the
project's repository at `docs/adr/0001-<decision>.md`, numbered in order, unless
the project already keeps such files elsewhere.

## When to write one

Only when at least one of these holds:

- The choice is costly to reverse: a data format, a public interface, a
  framework, a service the project depends on.
- It would surprise the next worker, who would otherwise "fix" it.

A new project's stack always gets one. A library that is easy to swap, a name or
a bug fix does not.

## Format

```markdown
# <number>. <The choice, as a statement>

<Date>

## Context

<What forced a choice, and the facts it rests on.>

## Decision

<What was chosen, in the present tense.>

## Options rejected

- <Option>: <why it lost, in one line.>

## Consequences

- <What becomes easier, what becomes harder, and what would make us revisit it.>
```

## Changing one

Never rewrite a record. Write a new one whose context names the record it
replaces, and add one line at the top of the old one: `Replaced by <number>.`
Replacing a record needs the owner's approval, which the plan asks for.

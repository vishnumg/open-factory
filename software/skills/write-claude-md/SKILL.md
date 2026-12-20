---
name: write-claude-md
description: What goes in a project's CLAUDE.md so the next task starts informed. Use when starting a project or when a task learns a convention or command worth keeping.
---
# Write CLAUDE.md

`CLAUDE.md` at the repository root is how a project teaches every future
worker. Claude Code reads it on its own. Keep it short: a page, not a manual.

Include:

- One line on what the project is.
- The commands to install, run, test, lint and build, exactly as typed.
- The layout: which directories hold what, in a few lines.
- Conventions a newcomer would get wrong: naming, where logic lives, what not
  to change by hand (generated files, lockfiles), how to check a change.

When the same mistake happens twice, prefer a check over another line of
prose: a type, a lint rule, a test or a CI step that fails with a message
naming the fix. Nothing fails when a worker skips a sentence in `CLAUDE.md`,
so keep prose for judgment calls that no check can express.

Leave out what the code or README already makes obvious, history, and anything
secret. When a project already has an `AGENTS.md`, keep one file and point the
other at it.

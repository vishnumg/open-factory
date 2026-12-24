---
name: start-a-project
description: What a new project's first pull request contains, and mainstream stack choices per kind of project. Use when the repository is empty or the request starts a new project.
---
# Start a project

A new project's first pull request delivers something the person can run, and
everything the next task needs to keep working on it.

## The first pull request contains

- The first slice of the app, working end to end, however small.
- Tests, runnable with one command, covering the logic of that slice.
- A README: what the project is, how to install, run, test and build it.
- A CI workflow (`.github/workflows/ci.yml`) that runs the same checks.
- A `.gitignore` for the stack.
- A `CLAUDE.md` (see the `write-claude-md` skill).
- A verification skill for the project, for a web app, CLI or service (see
  below).
- A lockfile, so installs are reproducible.
- The first feature spec (see the `write-a-spec` skill).
- A decision record of the stack (see the `record-a-decision` skill).

## The project's verification skill

Write `.claude/skills/verify-<project>/SKILL.md`, with `name` and `description`
front matter, so every later task can drive this app the way a user does
without working it out again. Base it on the general `verify-a-web-app` or
`verify-a-cli` skill, with this project's real commands, ports, routes,
selectors and prompts in place of examples:

- **Launch:** the command that starts the app from a clean checkout, and how
  to tell it is ready to use.
- **Drive:** how to exercise the first slice's features, with stable handles
  (labels, test ids, routes, prompt text) rather than positions.
- **Evidence:** what to capture (screenshots, output, exit codes, files
  written) and where it is saved.
- **Cleanup:** how to stop only what the check started, keeping the evidence.

Run the skill once, end to end, before opening the pull request. A skill that
was never run is a draft. When a later task adds a feature, it adds that
feature's steps to the skill.

Keep the scaffold minimal: no tools, layers or configuration the first slice
does not use.

## Stack choices

Prefer what the request or the person names. Otherwise pick mainstream,
well-kept tools for the kind, and say why in the plan:

| Kind | Default |
| --- | --- |
| Web app, static or client-side | TypeScript, Vite, Vitest, ESLint, Prettier; Playwright for browser checks |
| Web app with a server | The above for the client; a framework the request suggests, otherwise Node.js with TypeScript |
| CLI | Rust with clap, or Go with the standard library, when a single binary matters; Python with argparse or Typer for scripts |
| Library | The language its users are in, with that language's standard test and packaging tools |
| Service or API | Go or TypeScript, with an HTTP framework that is standard for the language |

Pin language versions in the project's version file (`.nvmrc`,
`.python-version`, `rust-toolchain.toml`, `go.mod`).

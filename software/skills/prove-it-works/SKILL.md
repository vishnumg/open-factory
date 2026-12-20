---
name: prove-it-works
description: How to show a change works, with tests that check behaviour and evidence from the real program. Use when writing or reviewing tests, and before calling any change done.
---
# Prove it works

A change is done when you have watched it work, not when it compiles or when
the tests you wrote pass.

## Check the real thing

- Run the feature, read the actual value, inspect the actual diff. A file's
  timestamp, a log line saying "done", cached output or a worker's own report
  are not evidence.
- Check on the surface the user touches: the page in a browser, the command in
  a terminal, the request against the running service (see `verify-a-web-app`,
  `verify-a-cli`, or the project's own `verify-<project>` skill in
  `.claude/skills/`).
- A check on the wrong surface, or one whose result you cannot read, is not a
  pass. Say so, and say what remains unchecked.
- When a check fails, first make sure the check itself is right.

## Test behaviour, not internals

A test claims something about what the code's users can see through its
interface: return values, errors, state they can read back, and effects on
other systems. Private helpers, call order and intermediate data are
internals.

Judge each test against two imagined edits:

- **Break the behaviour** (a wrong value, a skipped or doubled effect). If the
  test still passes, it proves nothing. Usual causes: a loose assertion, an
  expected value computed by the code under test, an assertion on data the
  test built itself.
- **Change the internals** and keep every result the same. If the test fails,
  it is tied to the implementation.

Keep tests that catch the first edit and survive the second. Derive expected
values from the requirement, not from the code. Mock only at boundaries the
project already isolates (network, clock, third-party services).

## Test first when it is cheap

For a bug, or an acceptance criterion with an obvious local test, write the
test first, run it, and see it fail for the right reason before you change the
code. Skip a new test when it would need brittle mocks, slow end-to-end setup
or production-only state; use the closest useful check instead, such as a
script, and keep its output. No test is better than a bad test.

## Build in checked steps

Break the work into small steps that each end in a state you can check. Run
the check before starting the next step, and commit each step on its own.

## Report the evidence

In the pull request, list each check, the command, and what it printed.
Include what you could not check, so the person knows what to try.

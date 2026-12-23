---
name: write-a-spec
description: The format of a feature spec, the file that says what a feature does now. Use when planning or building a change to a feature's behaviour, and when reviewing one.
---
# Write a feature spec

A feature spec says what one feature does now, so that the next task starts
informed. It lives in the project's repository at `docs/specs/<feature>.md`,
unless the project already keeps such files elsewhere.

```markdown
# <Feature>

<Purpose: who uses it and what it gives them, in one or two sentences.>

## Acceptance criteria

- When <trigger>, the <system> shall <response>.
- The <system> shall <response that always holds>.

## Limits

- <A size, speed, platform or failure the feature is known to have.>

## Left out

- <What a reader might expect and will not find, and why.>
```

- **It describes the present.** Edit it whenever the behaviour changes, in the
  same pull request as the code. Leave out history, plans and who asked.
- **One criterion is one behaviour that a test can check.** Include the failure
  cases.
- **It says what, not how.** Name files and functions only where a user of the
  feature sees them.
- **A bug fix that restores the described behaviour changes nothing here.** If
  the spec was silent on the case, add the criterion.
- **Leave out a heading that would be empty.** A page is long.

Write one spec for each feature a user would name, not for each module.

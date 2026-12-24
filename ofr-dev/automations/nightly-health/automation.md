---
worker: triage
triggers:
  - provider: schedule
    event: cron_fired
    schedule:
      cron: "30 3 * * *"
---
Check the health of ofr's main branch: list open pull requests that have been
waiting more than three days for review, and any TODO or FIXME added in the
last week. Report what you find. Do not change code.

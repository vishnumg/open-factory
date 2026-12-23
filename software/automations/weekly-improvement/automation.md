---
displayName: Weekly improvement round
# Off until the runtime offers this factory's history and a comparison of two
# factory versions. Without them every round would end at its first step.
enabled: false
stage: improve
triggers:
  - provider: schedule
    event: cron_fired
    schedule:
      name: monday
      # Mondays at 03:30 UTC, 09:00 in India.
      cron: "30 3 * * 1"
---
Run this week's improvement round on the software factory.

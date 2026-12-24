---
displayName: Weekly improvement round
# A round needs a runtime with this factory's history and a comparison of two
# factory versions. In SuperQode Web the schedule also has a switch of its own.
enabled: true
stage: improve
triggers:
  - provider: schedule
    event: cron_fired
    schedule:
      name: monday
      # Mondays at 04:30 UTC, 10:00 in India.
      cron: "30 4 * * 1"
---
Run this week's improvement round on the coloring book factory.

---
triggers:
  - provider: slack
    event: app_mention
    filter:
      channels: ["#open-factory"]
---
Someone mentioned you in Slack. Their message and the thread are in the event
payload. ofr posts your final message in that thread, so end with your reply to
them.

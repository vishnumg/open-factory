---
worker: triage
triggers:
  - provider: webhook
    event: received
    filter:
      webhook_ids: [ci-alerts]
      payload:
        status: [failed]
---
CI reported a failure for ofr. The failing job and its log excerpt are in the
event payload. Work out which crate and test are failing and what the likely
cause is. Do not change code.

---
type: concept
domain: cloud
status: imported
aliases:
  - EventBridge
sources:
  - https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-what-is-how-it-works-concepts.html
  - https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-create-rule-schedule.html
  - https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-schema.html
---

# Amazon EventBridge

Serverless event-routing service for event-driven applications. Event buses
route matching events, while Amazon CloudWatch alarms evaluate metric or
composite-alarm conditions.

- EventBridge includes and extends the service formerly called CloudWatch
  Events
- **Events:** Rules match supported AWS service, custom application, or SaaS
  partner events and deliver them to configured targets. Delivery is
  asynchronous and is not guaranteed to be instantaneous
- **Schedules:** Use EventBridge Scheduler for new recurring or one-time
  schedules. Scheduled event-bus rules are a legacy feature
- **Event bus:** Router that receives events and sends matching events to zero
  or more targets according to rules

![[Attachments/Cloud/Amazon EventBridge/Exported image 20260724102517-0.png|Example Destinations Example Source JSON 1 version...]] ![[Attachments/Cloud/Amazon EventBridge/Exported image 20260724102522-1.png|Schedule Cron jobs scheduled scripts Schedule Ever...]]

## Schema Registry

EventBridge can discover events on a bus and infer their schemas when schema
discovery is enabled.

- Schemas can generate language-specific code bindings
- Discovery can incur charges and can observe cross-account events; treat event
  contents as potentially sensitive and configure it deliberately

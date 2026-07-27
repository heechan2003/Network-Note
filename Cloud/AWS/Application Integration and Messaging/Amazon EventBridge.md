---
type: concept
domain: cloud
status: imported
aliases:
  - EventBridge
---

# Amazon EventBridge

Alarms react to numbers(metrics), EventBridge Reacts to state changes (events) or time (schedules)

- Formerly CloudWatch Events
- **State Changes:** Reacts instantly when something happens in AWS account
- **Scheduled CRON Jobs:** Scheduled Scripts
- **Event Bus:** Central router that receives events from multiple sources and delivers them to the correct destinations based on routing rules

![[Attachments/Cloud/Amazon EventBridge/Exported image 20260724102517-0.png|Example Destinations Example Source JSON 1 version...]] ![[Attachments/Cloud/Amazon EventBridge/Exported image 20260724102522-1.png|Schedule Cron jobs scheduled scripts Schedule Ever...]]  

## Schema Registry

EventBridge can analyze the events in your bus and infer the schema

- Allows to generate code for app, that will know in advance how data is structured in the event bus
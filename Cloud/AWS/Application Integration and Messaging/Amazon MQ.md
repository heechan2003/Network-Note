---
type: concept
domain: cloud
status: imported
aliases:
  - MQ
---

# Amazon MQ

Managed message broker service that allows you to lift and shift existing applications on premise directly into AWS without rewriting any code
 
## Engines

### Apache ActiveMQ

Runs primary broker instance in one AZ and standby broker instance in second AZ

- Data replicated across both
- Active instance fails then Amazon MQ automatically fails over standby instance

![[Attachments/Cloud/Amazon MQ/Exported image 20260724102139-0.png|Region M useast1 ACTIVE Availability Zone useast1a...]]  

### RabbitMQ

Connects multiple broker instances across multiple AZs into a single logical cluster behind a single network endpoint for redundancy and high throughput
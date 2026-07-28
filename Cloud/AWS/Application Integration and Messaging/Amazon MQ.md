---
type: concept
domain: cloud
status: reviewed
aliases:
  - MQ
sources:
  - https://docs.aws.amazon.com/amazon-mq/latest/developer-guide/amazon-mq-broker-architecture.html
  - https://docs.aws.amazon.com/amazon-mq/latest/developer-guide/rabbitmq-broker-architecture.html
---

# Amazon MQ

Managed message-broker service for Apache ActiveMQ and RabbitMQ. Compatibility
with familiar engines and protocols can reduce migration changes, but it does
not guarantee that an on-premises application can move without code,
configuration, networking, security, or client-library changes.

## Engines

### Apache ActiveMQ

ActiveMQ supports a single-instance broker or an active/standby pair. In an
active/standby deployment, the brokers run in different Availability Zones.

- The pair uses shared, multi-AZ Amazon EFS storage
- If the active broker fails or enters maintenance, the standby becomes active;
  clients must use the provided failover endpoints and compatible retry logic

![[Attachments/Cloud/Amazon MQ/Exported image 20260724102139-0.png|Region M useast1 ACTIVE Availability Zone useast1a...]]

### RabbitMQ

RabbitMQ supports single-instance and three-node cluster deployments. A
three-node cluster distributes brokers across Availability Zones behind one
network endpoint for improved availability; throughput still depends on queue
type, topology, instance size, and workload.

---
type: concept
domain: cloud
status: imported
aliases:
  - Decoupling Overview
  - Application Integration Overview
sources:
  - https://docs.aws.amazon.com/pdfs/decision-guides/latest/sns-or-sqs-or-eventbridge/sns-or-sqs-or-eventbridge.pdf
---

# AWS Application Integration Overview

These services solve different integration problems:

- Amazon SQS buffers messages for pull-based consumers and persists them until
  deletion or expiry
- Amazon SNS pushes one publication to multiple subscribers
- Amazon EventBridge matches events against rules and routes them to targets
- Amazon Kinesis Data Streams retains ordered records for stream consumers

Delivery, ordering, retention, retry, and throughput guarantees differ. Choose
them explicitly rather than treating the services as interchangeable.

![[Attachments/Cloud/AWS Application Integration Overview/Exported image 20260724102142-0.png|SQS SNS Kinesis Consumer pull data Push data to ma...]]

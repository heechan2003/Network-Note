---
type: concept
domain: cloud
status: reviewed
aliases:
  - SNS
  - Simple Notification Service
sources:
  - https://docs.aws.amazon.com/sns/latest/dg/welcome-features.html
  - https://docs.aws.amazon.com/sns/latest/dg/fifo-message-delivery.html
  - https://docs.aws.amazon.com/sns/latest/dg/fifo-message-durability.html
---

# Amazon Simple Notification Service (SNS)

Managed push-based publish/subscribe messaging service.

- A publisher sends a message once to a topic, and SNS attempts asynchronous
  delivery to each matching subscription

## SNS Standard

High throughput, best-effort ordering, and delivery semantics that depend on
the endpoint type. Subscribers must tolerate retries and possible duplicates
where the protocol is at least once.

## SNS FIFO

Provides message-group ordering and deduplication.

- Supports Amazon SQS FIFO and standard queue subscriptions
- FIFO ordering and deduplication are preserved when delivered to an SQS FIFO
  queue; an SQS standard subscriber remains best-effort and at least once
- Direct email, SMS, mobile-push, and HTTP/S subscriptions are not supported
  for FIFO topics

## SNS Common Subscribers

HTTP/HTTPS Endpoints (Webhooks)
AWS Lambda functions
Amazon SQS queues
Mobile Push / SMS / Email

![[Attachments/Cloud/Amazon Simple Notification Service (SNS)/Exported image 20260724102124-0.png|topics limit Subscribers publish SQS Lambda Kinesi...]]

## Fan Out Pattern

![[Attachments/Cloud/Amazon Simple Notification Service (SNS)/Exported image 20260724102125-1.png|SQS Queue Fraud Service Buying Service Shipping SN...]]

Publish once to SNS and deliver a copy to each subscribed SQS queue.

- Delivery is asynchronous and can be retried
- Durable services reduce loss risk, but a claim of “no loss” requires correct
  queue policies, retry behavior, dead-letter queues, monitoring, and
  application-level processing guarantees
- SQS allows for data persistence, delayed processing and retries of work
- The SQS queue access policy must allow the SNS topic to send messages
- Scalable with more SQS queues over time

## SNS Message Filtering

![[Attachments/Cloud/Amazon Simple Notification Service (SNS)/Exported image 20260724102127-2.png|Filter Policy State Placed SQS Queue Placed orders...]]

JSON policy that controls which publications a subscription receives. Filters
can inspect message attributes or, when configured, the message body.

- Without a filter policy, the subscription receives every message that SNS
  successfully delivers

## Security

- Server-side encryption can protect stored message content with AWS KMS
- IAM and SNS resource policies control management, publishing, and
  subscription access
- Use least-privilege conditions such as a specific source ARN when allowing
  another AWS service to publish

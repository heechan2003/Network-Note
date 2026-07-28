---
type: concept
domain: cloud
status: reviewed
aliases:
  - SQS
  - Amazon SQS
  - Simple Queue Service
sources:
  - https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/quotas-messages.html
  - https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues-exactly-once-processing.html
  - https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html
---

# Amazon Simple Queue Service (SQS)

Instead of one component calling another directly, a producer can send a
message to SQS and a consumer can retrieve it when ready.

- Message size: 1 byte to 1 MiB. The SQS Extended Client Libraries for Java and
  Python can store a payload of up to 2 GB in S3 and send an S3 reference in
  the SQS message
- Retention: Message can live in a queue from 1 minute up to 14 days (Default 4 days)
- Scales automatically

![[Attachments/Cloud/Amazon Simple Queue Service (SQS)/Exported image 20260724102107-0.png|Consumer Producer Consumer Send messages Producer ...]]

## Standard Queue

Best-effort-order queue; messages can arrive out of order.

- Oldest offering, fully managed service
- At least once delivery
- Very high, nearly unlimited API throughput, subject to service quotas and
  in-flight-message limits; queue backlog size is not capped
- Decoupling standard web services

### Message Producing

Produced to SQS using SDK (Send Message API)

![[Attachments/Cloud/Amazon Simple Queue Service (SQS)/Exported image 20260724102109-1.png|000 Sent to SQS Message Up to 1024 KB]]

### Message Consuming

- Poll SQS for messages, up to 10 at a time
- Process the messages (e.g. insert message into RDS database)
- Delete a successfully processed message using `DeleteMessage`

![[Attachments/Cloud/Amazon Simple Queue Service (SQS)/Exported image 20260724102111-2.png|Poll Receive 100 000 000 messages insert Amazon Co...]]

## FIFO Queue

First-in, first-out queue with ordering scoped to a message group.

- Deduplication prevents SQS from introducing duplicate sends with the same
  deduplication ID during the five-minute deduplication interval
- Consumers must still be idempotent because processing can repeat if a
  message is received but not deleted
- Default throughput is 300 API requests per second per action and up to 3,000
  messages per second with batches of 10. High-throughput mode has much higher,
  Region-specific quotas
- Common use cases include financial workflows, inventory updates, and seat
  reservations
 ![[Attachments/Cloud/Amazon Simple Queue Service (SQS)/Exported image 20260724102113-3.png|Send messages Poll messages Producer D Consumer 4 ...]]

Messages in the same group become available to consumers in order.

- Ordering by Message Group ID

## Visibility Timeout

When a consumer receives a message, it remains in the queue but is temporarily
hidden from other consumers.

- The default visibility timeout is 30 seconds and is configurable
- If the consumer does not delete the message before the timeout expires, the
  message becomes visible again and can be processed another time

![[Attachments/Cloud/Amazon Simple Queue Service (SQS)/Exported image 20260724102114-4.png|ReceiveMessage ReceiveMessage ReceiveMessage Recei...]]

### Mitigation

- Configure a timeout appropriate to normal processing duration
- Use `ChangeMessageVisibility` to extend or shorten it dynamically
- Make handlers idempotent and use a dead-letter queue for repeated failures

## Long Polling

Long polling lets a receive request wait up to 20 seconds for a message.

- It reduces API calls and the number of empty responses, but does not
  guarantee that every response contains a message

![[Attachments/Cloud/Amazon Simple Queue Service (SQS)/Exported image 20260724102115-5.png|message D SQS Queue 1 poll Consumer]]

## DLQ (Dead-Letter Queues)

After a configured maximum receive count, SQS can move a repeatedly received
message to a separate dead-letter queue.

- This isolates failures for inspection and redrive; set retention and
  monitoring deliberately

## Security

Encryption in transit: HTTPS endpoints
Encryption at rest: Server-side encryption with an SQS-owned key or an AWS KMS
key
Access control: IAM identity policies and SQS resource policies

- Resource policies can grant cross-account access or allow a specific AWS
  service and source resource to send to the queue

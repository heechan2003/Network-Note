---
type: concept
domain: cloud
status: imported
aliases:
  - SQS
  - Amazon SQS
  - Simple Queue Service
---

# Amazon Simple Queue Service (SQS)

Instead of App A talking directly to App B, App drops message to SQS, App B picks up from SQS when ready

- Message Size: Max payload is 256kb, Use SQS extended Client Library, which stores the file in Amazon S3 and passes a small link pointer to SQS
- Retention: Message can live in a queue from 1 minute up to 14 days (Default 4 days)
- Scales automatically

![[Attachments/Cloud/Amazon Simple Queue Service (SQS)/Exported image 20260724102107-0.png|Consumer Producer Consumer Send messages Producer ...]]  

## Standard Queue

Best Effort Queue (messages can arrive out of order)

- Oldest offering, fully managed service
- At least once delivery
- Unlimited throughput, unlimited number of messages in queue
- Decoupling standard web services
 
### Message Producing

Produced to SQS using SDK (Send Message API)

![[Attachments/Cloud/Amazon Simple Queue Service (SQS)/Exported image 20260724102109-1.png|000 Sent to SQS Message Up to 1024 KB]]  

### Message Consuming

- Poll SQS for messages (up to 10 messages at a time
- Process the messages (e.g. insert message into RDS database)
- Delete Message using DeleteMessageAPI

![[Attachments/Cloud/Amazon Simple Queue Service (SQS)/Exported image 20260724102111-2.png|Poll Receive 100 000 000 messages insert Amazon Co...]]  

## FIFO Queue

First in First out queue

- Exactly Once delivery (No duplications)
- Limited 3000 TPS batching
- Banking transactions, inventory updats, booking seats
 ![[Attachments/Cloud/Amazon Simple Queue Service (SQS)/Exported image 20260724102113-3.png|Send messages Poll messages Producer D Consumer 4 ...]]

Message processed in order by the consumer

- Ordering by Message Group ID
 
## Visibility Timeout

When a consumer (EC2 instance or Lambda) pulls message, message becomes invisible to other consumers so they don't process it twice

- Default message visibility timer: 30seconds (Message has 30 seconds to be processed)
- If message is not processed within the visibility timeout, it will be processed twice

![[Attachments/Cloud/Amazon Simple Queue Service (SQS)/Exported image 20260724102114-4.png|ReceiveMessage ReceiveMessage ReceiveMessage Recei...]]  

### Mitigation

- Increase visibility timeout
- Use ChangeMessageVisibility API to ask more time dynamically
 
## Long Polling

Instead of constantly checking SQS for message, Long polling tells customer to wait up to 20seconds for a message to arrive before giving up

- Reduce cost and eliminate empty responses

![[Attachments/Cloud/Amazon Simple Queue Service (SQS)/Exported image 20260724102115-5.png|message D SQS Queue 1 poll Consumer]]  

## DLQ (Dead-Letter Queues)

If a message fails to process multiple times, SQS moves it to a seperate DLQ

- Seperates from main traffic for speed
 
## Security

Encryption: In flight HTTPS, At rest using KMS, Client encryption available  
Access Controls: IAM policies to regulate access to the SQS API  
SQS Access policies: Similar to S3 bucke policies

- Cross account access to SQS queues, Allowing other services to write to an SQS queue
# Simple Notification Service

Push Mechanism using Publish/Subscribe model

- App publishes message oncce to an SNS topic, SNS instantly broadcasts that message out to all registered subscribers
 
### SNS Standard

High throughput, best effort ordering, at least once delivery
 
### SNS FIFO

Strict ordering, exactly once delivery, limited throughput

- SNS FIFO can only talk to SQS FIFO queue subscriber
 
## SNS Common Subscribers

HTTP/HTTPS Endpoints (Webhooks)  
AWS Lambda functions  
Amazon SQS queues  
Mobile Push / SMS / Email

![topics limit Subscribers publish SQS Lambda Kinesi...](Exported%20image%2020260724102124-0.png)  

## Fan Out Pattern

![SQS Queue Fraud Service Buying Service Shipping SN...](Exported%20image%2020260724102125-1.png)

Push Once in SNS, receive in all SQS queues that are subscribers

- SNS copies the message into every SQS queue instantly
- Fully decoupled no loss
- SQS allows for data persistence, delayed processing and retries of work
- SQS queue access policy must allow for SNS write
- Scalable with more SQS queues over time
 
## SNS Message Filtering

![Filter Policy State Placed SQS Queue Placed orders...](Exported%20image%2020260724102127-2.png)

JSON policy used to filter messages sent to SNS topic's subscriptions

- No filter policy, receive every message
 
## Security

## Encryption at Rest: Handled natively via AWS KMS (Server-Side Encryption)￼Access Control: Use SNS Access Policies to allow other AWS accounts or specific services to publish messages directly to your topic
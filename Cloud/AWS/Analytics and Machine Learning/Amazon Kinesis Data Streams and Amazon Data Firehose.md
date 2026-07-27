---
type: concept
domain: cloud
status: imported
aliases:
  - Kinesis
  - Kinesis Data Streams
  - Amazon Data Firehose
---

![[Attachments/Cloud/Amazon Kinesis Data Streams and Amazon Data Firehose/Exported image 20260724102130-0.png|Kinesis Data Streams vs Amazon Data Firehose Kines...]]  

# Amazon Kinesis Data Streams and Amazon Data Firehose

Custom-built stream where you collect data and process it immediately

- Shard Mechanic: Streams are made of shards, shards define scale. One shard gives 1MB/sec input and 2MB/sec output
    - Scale up: split shards
    - Scale down: merge shards
- Data retention: Can't be deleted from Kinesis until expired (24 hrs up to 365 days)

![[Attachments/Cloud/Amazon Kinesis Data Streams and Amazon Data Firehose/Exported image 20260724102132-1.png|Realtime data Consumers Application Click Streams ...]]  

## Amazon Data Firehose

Completely managed, serverless pipe designed to dump straming data directly into a storage destination

- No shards: Scales automatically, no management needed

![[Attachments/Cloud/Amazon Kinesis Data Streams and Amazon Data Firehose/Exported image 20260724102133-2.png|Amazon Data Firehose 3rdparty Partner Destinations...]]  

### Buffer Rule

Firehouse not purely real time. Groups data into batches based on buffer size or a buffer time
 
### Destinations

S3  
Redshift  
OpenSearch  
Third party HTTP tool
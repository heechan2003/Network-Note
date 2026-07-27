---
type: concept
domain: cloud
status: imported
aliases:
  - DynamoDB
---

# Amazon DynamoDB

AWS's flagship NoSQL database service

- Fully managed, highly available with replication across multiple AZs
- Scales to massive workloads, distributed database
 
## Architecture

Key-Value/Document Store: Stores simple data pairs or JSON objects  
Serverless: There are no instances, OS patches, or clusters to manage. Scales sotrage and compute entirely automatically

![[Attachments/Cloud/Amazon DynamoDB/Exported image 20260724102238-0.png|Primary Key Attributes Partition Key Sort Key User...]]

- TTL: Automatically deletes items after an expiry timestamp
    - Reduce stored data by keeping only current items, adhere to regulatory obligations, web session handling
- Max 400K for each item in table
 
### Partition Key

Key value used to decide where the data lives / distribute data across partitions

- Data distribution key
- Managed by AWS
- High Cardinality: Lots of unique values
- Low Cardinality: Few unique values
 
### Sort Key

Optional Key attribute that allows multiple items with same partition key

- Ordered by Sort Key
 
### Primary Key

Combines both partition key and sort key increasing partition numbers to the table
 
### Local Secondary Index (LSI)

Same Partition Key, Different Sort Key

- Allows additional query patterns within the same partition
 
### Global Secondary Index (GSI)

Different Partition key, Optional Sort Key
 
## Capacity Modes

### Provisioned Mode

Default / Specify number of reads/writes per second

- Specify exact Read Capacity units (RCUs) and Write Capacity Units (WCUs) you expect
- Use for predictable, steady traffic to save money
- Auto Scaling: Can be enabled to Increase and decrease capacity automatically
 
### On-demand Capacity Mode

Pay strictly per request, use for unpredictable workloads where application traffic spikes out of nowhere
 
## Read Modes

### Eventually Consistent Read

Cheaper, Faster read mode

- Replication might not be fully completed and return stale data
 
### Strongly Consistent Read

DynamoDB ensures latest data

- More read capacity consumed
 
## DynamoDB Accelerator (DAX)

An in-memory cache built specifically for DynamoDB

- Sits directly infront of table
- Drops milliseconds latency to micro seconds

![[Attachments/Cloud/Amazon DynamoDB/Exported image 20260724102239-1.png|Application DAX Cluster CACHE CACHE CACHE ... Node...]]  

## DynamoDB Streams

Captures a real-time Log of every time data is added, changed, deleted in table

- links directly to AWS Lambda

![[Attachments/Cloud/Amazon DynamoDB/Exported image 20260724102241-2.png|Processing Layer messaging, notifications Amazon S...]]  

## DynamoDB Global Tables

Make DynamoDB table accessible with low latency in multiple regions

- Active-Active replication
- Apps can READ and WRITE to the table in any region
- DynamoDB streams prequisite

![[Attachments/Cloud/Amazon DynamoDB/Exported image 20260724102242-3.png|GLOBAL TABLE Table Table USEAST1 APSOUTHEAST2 twow...]]
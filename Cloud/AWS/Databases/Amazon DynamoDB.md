---
type: concept
domain: cloud
status: imported
aliases:
  - DynamoDB
sources:
  - https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Constraints.html
  - https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/TTL.html
  - https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/SecondaryIndexes.html
  - https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.html
  - https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_HowItWorks.html
---

# Amazon DynamoDB

Managed key-value and document database service.

- Fully managed, highly available with replication across multiple AZs
- Scales to massive workloads, distributed database

## Architecture

Key-value/document store: Stores items containing attributes, including nested
document types.

Serverless: There are no instances, operating-system patches, or database
clusters for the customer to manage. DynamoDB partitions and scales service
resources within its documented quotas and capacity behavior.

![[Attachments/Cloud/Amazon DynamoDB/Exported image 20260724102238-0.png|Primary Key Attributes Partition Key Sort Key User...]]

- TTL: Marks items for asynchronous deletion after an expiry timestamp
    - Reduce stored data by keeping only current items, adhere to regulatory obligations, web session handling
    - Expired items can remain visible and billable until the background
      process deletes them, typically within a few days
- Maximum item size is 400 KB, including attribute names and values

### Partition Key

Key value that DynamoDB hashes to distribute items across physical partitions.

- A well-distributed, high-cardinality key can help avoid concentrated traffic
- Physical partition management is handled by DynamoDB

### Sort Key

Optional key attribute that permits multiple items with the same partition key.

- Items sharing a partition key are ordered by sort-key value

### Primary Key

Uniquely identifies each item. It is either a simple partition key or a
composite partition key plus sort key.

### Local Secondary Index (LSI)

Uses the same partition key as the base table and a different sort key.

- Must be created with the table and cannot later be removed independently
- Allows additional query patterns within an item collection
- Each item collection for a table with an LSI has a 10-GB limit
- Supports eventual or strong consistency

### Global Secondary Index (GSI)

Can use a different partition key and an optional sort key.

- Can be added or removed after table creation
- Has separate capacity behavior and is updated asynchronously
- Supports eventually consistent reads, not strongly consistent reads

## Capacity Modes

### Provisioned Mode

Specify read and write throughput rather than relying on request-driven
capacity.

- Configure read capacity units (RCUs) and write capacity units (WCUs)
- Can be cost-effective for predictable, steady traffic
- Auto Scaling can adjust provisioned capacity within configured bounds

### On-demand Capacity Mode

Automatically accommodates request traffic and charges for read and write
request units, plus applicable storage, backup, replication, and other feature
usage. It is useful for unpredictable workloads, but still has scaling and quota
behavior that applications must handle.

## Read Modes

### Eventually Consistent Read

Lower-capacity-cost read mode.

- Replication might not be fully completed and return stale data

### Strongly Consistent Read

Returns the latest successful write from the Region where the read occurs.

- Consumes more read capacity than an eventually consistent read
- Supported for base tables and LSIs, but not GSIs or DynamoDB Streams

## DynamoDB Accelerator (DAX)

Managed, DynamoDB-compatible in-memory cache.

- Applications use the DAX client endpoint in front of the table
- Can reduce read latency from milliseconds to microseconds for cache hits
- Cached reads are eventually consistent; strongly consistent reads pass
  through to DynamoDB

![[Attachments/Cloud/Amazon DynamoDB/Exported image 20260724102239-1.png|Application DAX Cluster CACHE CACHE CACHE ... Node...]]

## DynamoDB Streams

Captures a near-real-time, ordered record of item-level creates, updates, and
deletes when enabled.

- Records remain available for up to 24 hours
- Can invoke AWS Lambda through an event source mapping; Lambda processing is
  at least once, so consumers should be idempotent

![[Attachments/Cloud/Amazon DynamoDB/Exported image 20260724102241-2.png|Processing Layer messaging, notifications Amazon S...]]

## DynamoDB Global Tables

Replicates a DynamoDB table across multiple Regions.

- Replicas are multi-active: applications can read and write in participating
  Regions
- Multi-Region eventual consistency (MREC) is the default and replicates
  asynchronously
- Multi-Region strong consistency (MRSC) synchronously replicates writes and
  supports strongly consistent reads across its required three-Region
  topology, subject to feature and Region restrictions
- DynamoDB manages replication. MREC uses Streams internally and enables them
  automatically; MRSC does not require Streams for replication

![[Attachments/Cloud/Amazon DynamoDB/Exported image 20260724102242-3.png|GLOBAL TABLE Table Table USEAST1 APSOUTHEAST2 twow...]]

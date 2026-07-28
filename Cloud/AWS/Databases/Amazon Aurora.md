---
type: concept
domain: cloud
status: imported
aliases:
  - Aurora
sources:
  - https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Overview.StorageReliability.html
  - https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Concepts.AuroraHighAvailability.html
  - https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database.configuration.requirements.html
  - https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/WhatsNew.html
  - https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/postgresql-ml.html
---

# Amazon Aurora

AWS-managed relational database engine compatible with MySQL or PostgreSQL.
Aurora's service implementation is purpose-built for AWS and is not itself an
open-source database.

- Cluster storage grows automatically. The maximum depends on engine version:
  current versions can support 256 TiB, while earlier versions can have a
  128-TiB limit
- A standard Aurora cluster supports up to 15 Aurora Replicas
- Storage is a distributed, shared layer replicated across multiple
  Availability Zones
- Supported Aurora MySQL versions can invoke Lambda functions through native
  SQL functions; this is different from an RDS event subscription

## Availability

- Aurora's documented storage architecture maintains six copies across three
  Availability Zones and uses four-copy write and three-copy read quorums
- Storage segments are continuously checked and repaired
- One Aurora instance is the writer
- With a suitable replica, service is typically restored in less than 60
  seconds during failover and often in less than 30 seconds; this is not a
  guaranteed upper bound
- Up to 15 Aurora read replicas
- Supports several forms of cross-Region replication

![[Attachments/Cloud/Amazon Aurora/Exported image 20260724102209-0.png|AZ 1 AZ 2 AZ 3 M R RR RR lw! R R R R R Shared stor...]]

## Auto Scaling

![[Attachments/Cloud/Amazon Aurora/Exported image 20260724102210-1.png|Aurora DB Cluster client Writer Endpoint Reader En...]]

- Aurora Auto Scaling adjusts the number of replicas that its scaling policy
  manages, within configured minimum and maximum values
- The reader endpoint balances new connections across eligible replicas; it
  does not load-balance individual queries within an existing connection
- The writer endpoint is also known as the cluster endpoint

## Custom Endpoints

Define a subset of Aurora instances as a custom endpoint

- Generally set up different custom endpoints for different workloads / Reader Endpoint not used

![[Attachments/Cloud/Amazon Aurora/Exported image 20260724102211-2.png|Analytical Queries Client Writer Endpoint Custom E...]]

## Serverless

Aurora Serverless v2 automatically adjusts database capacity based on demand.

- It can suit infrequent, intermittent, or unpredictable workloads
- It reduces capacity planning, but minimum capacity, scaling range, engine
  compatibility, and cost still require design
- Aurora Serverless v1 reached end of life on March 31, 2025; use Serverless v2
  for current designs

![[Attachments/Cloud/Amazon Aurora/Exported image 20260724102213-3.png|Client Proxy Fleet managed by Aurora Amazon Amazon...]]

## Global

Aurora Global Database

- One primary Region accepts writes
- Up to 10 secondary Regions are read-only until promoted
- Dedicated storage replication is typically under one second, not guaranteed
  to remain below one second
- A secondary cluster can contain up to 16 read-only instances because it has
  no writer; other global-database instance quotas also apply
- Regional readers can reduce read latency and improve cross-Region recovery

![[Attachments/Cloud/Amazon Aurora/Exported image 20260724102214-4.png|useast1 PRIMARY region Amazon Aurora Applications ...]]

## Aurora ML

Allows supported Aurora PostgreSQL versions to invoke selected managed AI/ML
services from SQL.

- Integrations include Amazon Comprehend, Amazon SageMaker AI, and Amazon
  Bedrock, subject to version and Region support

![[Attachments/Cloud/Amazon Aurora/Exported image 20260724102218-5.png|Application SQL query Recommended products? Amazon...]]

## Babelfish for Aurora PostgreSQL

Provides a Microsoft SQL Server-compatible endpoint and supports a subset of
T-SQL behavior for Aurora PostgreSQL.

- It can reduce migration changes for some SQL Server applications
- Compatibility is not complete; assess unsupported features and test the
  application before migration

![[Attachments/Cloud/Amazon Aurora/Exported image 20260724102220-6.png|Application Application SQL Server Client Driver P...]]

## Database Cloning

New Aurora DB cluster from an existing one

- Faster than snapshot and restore
- Uses copy-on-write protocol

![[Attachments/Cloud/Amazon Aurora/Exported image 20260724102221-7.png|Amazon Aurora clone Amazon Aurora Production Auror...]]

---
type: concept
domain: cloud
status: imported
aliases:
  - Aurora
---

# Amazon Aurora

Proprietary technology from AWS (not open sourced) AWS Cloud optimized

- Storage automatically grows in increments of 10GB up to 256 TB
- Up to 15 replicas, replication process faster than MySQL
- Storage: Distributed shared storage layer replicated across multiple AZs
- React to actual Database row changes: Aurora native mySQL function + Lambda
    - Not Event subscription
 
## Availability

- 6 Copies of data across 3 AZ
- 4 copies out of 6 needed for writes
- 3 copies out of 6 need for reads
- self healing with peer-to-peer replication
- One Aurora instance takes writes (master)
- Failover for master in less than 30 sec
- Up to 15 Aurora read replicas
- Support cross region replication

![[Attachments/Cloud/Amazon Aurora/Exported image 20260724102209-0.png|AZ 1 AZ 2 AZ 3 M R RR RR lw! R R R R R Shared stor...]]  

## Auto Scaling

![[Attachments/Cloud/Amazon Aurora/Exported image 20260724102210-1.png|Aurora DB Cluster client Writer Endpoint Reader En...]]

- Auto scaling for all read replicas all connected to Reader endpoint
- Writer Endpoint also known as cluster endpoint
 
## Custom Endpoints

Define a subset of Aurora instances as a custom endpoint

- Generally set up different custom endpoints for different workloads / Reader Endpoint not used

![[Attachments/Cloud/Amazon Aurora/Exported image 20260724102211-2.png|Analytical Queries Client Writer Endpoint Custom E...]]  

## Serverless

Automated database instantiation and auto-scaling based on actual usage

- good for infrequent, intermittent or unpredictable workloads
- No capacity planning needed, cost-effectient

![[Attachments/Cloud/Amazon Aurora/Exported image 20260724102213-3.png|Client Proxy Fleet managed by Aurora Amazon Amazon...]]  

## Global

Aurora Global Database

- 1 primary region (read/write)
- Up to 10 secondary (read-only) regions, replication lag less than 1 second
- Up to 16 replicas per secondary region
- Decrease latency

![[Attachments/Cloud/Amazon Aurora/Exported image 20260724102214-4.png|useast1 PRIMARY region Amazon Aurora Applications ...]]  

## Aurora ML

Enables to add ML-based predictions to applications via SQL

- Simple, optimized and secure integration between Aurora and AWS ML services

![[Attachments/Cloud/Amazon Aurora/Exported image 20260724102218-5.png|Application SQL query Recommended products? Amazon...]]  

## Babelfish for Aurora PostgreSQL

Allows Aurora PostgreSQL to understand commands targed for MS SQL server

- Microsoft SQL server based apps can work on Aurora PostgreSQL
- No to little code changes

![[Attachments/Cloud/Amazon Aurora/Exported image 20260724102220-6.png|Application Application SQL Server Client Driver P...]]  

## Database Cloning

New Aurora DB cluster from an existing one

- Faster than snapshot and restore
- Uses copy-on-write protocol

![[Attachments/Cloud/Amazon Aurora/Exported image 20260724102221-7.png|Amazon Aurora clone Amazon Aurora Production Auror...]]
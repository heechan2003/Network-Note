---
type: concept
domain: cloud
status: reviewed
aliases:
  - Shared AWS Database Features
sources:
  - https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ManagingAutomatedBackups.html
  - https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_StopInstance.html
  - https://docs.aws.amazon.com/opensearch-service/latest/developerguide/sql-support.html
  - https://docs.aws.amazon.com/timestream/latest/developerguide/AmazonTimestreamForLiveAnalytics-availability-change.html
  - https://docs.aws.amazon.com/qldb/latest/developerguide/getting-started-step-7.html
---

# AWS Database Services

## RDS Backup

RDS automated backups combine a daily storage snapshot with transaction logs
uploaded throughout the day.

- RDS typically uploads transaction logs every five minutes
- Point-in-time recovery is available within the configured retention window,
  up to the latest restorable time
- DB instance retention can be 0–35 days; Multi-AZ DB clusters use 1–35 days

Manual snapshots are initiated by the user.

- They remain until explicitly deleted, and billable snapshot storage can apply
- Restoring an RDS or Aurora backup or snapshot creates a new database resource

Stopping an eligible RDS DB instance can reduce compute charges temporarily,
but storage and backup charges continue and RDS automatically starts an
instance after seven consecutive stopped days. For a longer idle period, a
verified snapshot-and-delete workflow can be cheaper, but it changes recovery
time and must account for snapshot storage and configuration preservation.

### MySQL RDS Database or Aurora MySQL Cluster from S3

- Create a backup of an on-premises database (Percona XtraBackup for Aurora)
- Store it in Amazon S3
- Restore the supported backup format into a new RDS for MySQL DB instance or
  Aurora MySQL cluster; exact tools, formats, and version compatibility differ

## Security

Encryption at rest: Supported database services can use AWS KMS keys, but
encryption must be enabled and its scope varies by service and engine.

Encryption in transit: Use TLS and validate the current AWS certificate
authority. TLS availability and enforcement settings vary by engine.

IAM database authentication: Supported RDS and Aurora engines can exchange IAM
credentials for a short-lived authentication token. It is not a universal
authentication mode for every AWS database.

- Security groups control network access to RDS and Aurora resources
- Supported database and audit logs can be exported to CloudWatch Logs when
  explicitly configured

## Amazon RDS Proxy

Amazon RDS Proxy is a fully managed proxy for supported RDS and Aurora engines.

- Allows applications to pool and reuse database connections
- Can improve connection efficiency and reduce connection surges
- Is managed and highly available
- Can use IAM authentication and credentials stored in AWS Secrets Manager
- Runs inside a VPC and is not publicly accessible
 ![[Attachments/Cloud/AWS Database Services/Exported image 20260724102151-0.png|RDS Proxy VPC Lambda functions . ... Private subne...]]

## Specialty Databases

### Amazon OpenSearch Service

Managed deployments of OpenSearch, the successor to the
Elasticsearch-derived service formerly named Amazon Elasticsearch Service.

- Search any field, even partially match
- Commonly complements a system of record rather than replacing one
- Offers provisioned domains and OpenSearch Serverless collections
- Supports the OpenSearch query DSL as well as SQL and PPL interfaces
- Deployments
    - Multi-AZ designs improve availability; exact topology depends on the
      deployment mode
    - OpenSearch Dashboards is the current visualization interface
    - Provisioned-domain storage choices and Serverless storage behavior differ

### Amazon Neptune

Fully managed graph database.

- A common use case is traversing relationships such as a social network
- A production cluster can distribute storage across three Availability Zones
  and use replicas for read scaling and failover

### Amazon DocumentDB

Managed JSON document database with MongoDB API compatibility.

- Used to store, query, and index document data
- Uses cluster concepts similar to Aurora
- MongoDB compatibility is version- and feature-specific; it is not the
  MongoDB server and behavior can differ
- Supports highly available storage replicated across three Availability Zones

### Amazon Timestream for LiveAnalytics

Managed, serverless time-series database.

- Automatically scales within service quotas
- Existing customers can continue using it, but it closed to new customers on
  June 20, 2025. AWS recommends Amazon Timestream for InfluxDB as an
  alternative for new customers

### Amazon Keyspaces

A managed Apache Cassandra-compatible database service.

- Serverless, scalable, highly available, and fully managed by AWS

### Amazon QLDB

Amazon Quantum Ledger Database was a ledger database with an immutable,
cryptographically verifiable transaction log. AWS ended support on July 31,
2025; do not select it for a new design.

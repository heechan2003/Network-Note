---
type: concept
domain: cloud
status: imported
aliases:
  - RDS
  - Relational Database Services
sources:
  - https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Overview.DBInstance.html
  - https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ReadRepl.html
  - https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.MultiAZSingleStandby.html
  - https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/multi-az-db-clusters-concepts.html
  - https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Monitoring.OS.html
  - https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.MultiAZ.Migrating.html
---

# Amazon Relational Database Service (RDS)

Managed relational database service.

- Relational databases use defined schemas and constraints, although their
  flexibility depends on the engine and data types
- AWS manages common infrastructure, provisioning, backup, and maintenance
  tasks
- Standard RDS DB instances do not provide shell or SSH access
- Supported engines are Db2, MySQL, PostgreSQL, MariaDB, Oracle, Microsoft SQL
  Server, and Amazon Aurora
- RDS Custom provides OS and database customization for supported Oracle and
  SQL Server configurations; the customer assumes additional management
  responsibilities

## RDS Database Ports

These are common defaults and can be configured where the engine permits:

- Db2: `50000`
- PostgreSQL and Aurora PostgreSQL: `5432`
- MySQL, MariaDB, and Aurora MySQL: `3306`
- Oracle: `1521`
- Microsoft SQL Server: `1433`

## Capabilities

- Automated provisioning, OS patching
- Continuous backups and restore to specific timestamp
- Monitoring dashboards
- Read replicas for improved read performance
- Multi-AZ deployments for high availability and failover
- Maintenance windows for upgrades
- Scaling
- Managed storage and backups; implementation and supported storage types vary
  by engine and deployment
- RDS Event subscription: Infrastructure events ONLY

## Storage Auto Scaling

Increase storage on RDS DB instance dynamically

- RDS detects free database storage is running out
- Set Maximum storage threshold

![[Attachments/Cloud/Amazon Relational Database Service (RDS)/Exported image 20260724102155-0.png|Application ReadWrite Amazon RDS Storage]]

## Enhanced Monitoring

Enhanced Monitoring collects operating-system metrics through an agent and
delivers its JSON output to CloudWatch Logs. It includes:

- CPU by process
- Memory usage
- Disk usage
- Threads
- OS-level statistics

## RDS Read Replica

Asynchronously replicated copy of a source DB instance, generally used for read
scaling or disaster-recovery workflows.

- Replica count, topology, and feature support vary by database engine
- Replication is asynchronous, so a replica can lag the source
- A replica can be promoted to an independent, writable DB instance
- Applications direct eligible read-only workloads to replicas

![[Attachments/Cloud/Amazon Relational Database Service (RDS)/Exported image 20260724102156-1.png|Application reads writes reads reads R M R ASYNC A...]] ![[Attachments/Cloud/Amazon Relational Database Service (RDS)/Exported image 20260724102158-2.png|Production Reporting Application Application reads...]]

### Cost

Same-Region source-to-replica replication does not incur RDS data-transfer
charges, but the replica is still billed for its DB instance, storage, I/O,
backup, and other applicable resources.

![[Attachments/Cloud/Amazon Relational Database Service (RDS)/Exported image 20260724102159-3.png|Same Region Different AZ RegionAZ RegionAZ useast1...]]

## Multi-AZ

### Multi-AZ DB Instance Deployment

- Uses synchronous replication to one standby in another Availability Zone
- RDS retains one endpoint and changes its underlying network mapping during
  automatic failover; applications still need sensible DNS caching, connection
  timeouts, and retry behavior
- The standby cannot serve read traffic, so this deployment is for high
  availability rather than read scaling

![[Attachments/Cloud/Amazon Relational Database Service (RDS)/Exported image 20260724102203-4.png|Application writes reads One DNS name automatic fa...]]

### Multi-AZ DB Cluster Deployment

- For supported MySQL and PostgreSQL versions, a Multi-AZ DB cluster has one
  writer and two readable instances in three Availability Zones
- It uses semisynchronous engine-native replication and provides both failover
  targets and additional read capacity
- It is a distinct deployment type from an Aurora cluster

### Single-AZ to Multi-AZ DB Instance Conversion

- RDS takes a snapshot of the primary volumes
- It creates standby volumes from the snapshot
- It then establishes synchronous replication
- The conversion is designed to avoid downtime, but can affect I/O latency and
  workload performance, especially while storage initializes

![[Attachments/Cloud/Amazon Relational Database Service (RDS)/Exported image 20260724102205-5.png|RDS DB Standby DB instance M S SYNC Replication sn...]]

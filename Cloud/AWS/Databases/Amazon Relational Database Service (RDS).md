---
type: concept
domain: cloud
status: imported
aliases:
  - RDS
  - Relational Database Services
---

# Amazon Relational Database Service (RDS)

Managed DB service for DB that uses SQL

- Relational Database Has rigid schema
- Create databases in cloud managed by AWS
- Managed service, can't SSH into RDS
- Support MySQL, PostgreSQL, MariaDB, Oracle, MS SQL Server, and Amazon Aurora
- RDS Custom: Manage Orcale and Microsoft SQL Server Database with OS and database customization / Access to underlying databse and OS to configure settings, install patches...
 
## RDS Database Ports

PostgreSQL: 5432  
MySQL: 3306  
Oracle RDS: 1521  
MSSQL Server: 1433  
MariaDB: 3306 (same as MySQL)  
Aurora: 5432 (if PostgreSQL compatible) or 3306 (if MySQL compatible)
 
## Capabilities

- Automated provisioning, OS patching
- Continuous backups and restore to specific timestamp
- Monitoring dashboards
- Read replicas for improved read performance
- Multi AZ setup for Disaster recovery
- Maintenance windows for upgrades
- Scaling
- Storage backup by EBS
- RDS Event subscription: Infrastructure events ONLY
 
## Storage Auto Scaling

Increase storage on RDS DB instance dynamically

- RDS detects free database storage is running out
- Set Maximum storage threshold

![[Attachments/Cloud/Amazon Relational Database Service (RDS)/Exported image 20260724102155-0.png|Application ReadWrite Amazon RDS Storage]]  

## Enhanced Monitoring

Operating System metrics for CloudWatch  
Gives insider server view inlcuding

- CPU by process
- Memory usage
- Disk usage
- Threads
- OS-level statistics
 
## RDS Read Replica

Read-only copy of primary database used for scalibility

- Up to 15 read replicas
- Replication is async / eventually consistent
- Can be promoted to their own DB
- Only used for SELECT (=read) only kind of statements

![[Attachments/Cloud/Amazon Relational Database Service (RDS)/Exported image 20260724102156-1.png|Application reads writes reads reads R M R ASYNC A...]] ![[Attachments/Cloud/Amazon Relational Database Service (RDS)/Exported image 20260724102158-2.png|Production Reporting Application Application reads...]]  

### Cost

No cost Read Replicas within same region

![[Attachments/Cloud/Amazon Relational Database Service (RDS)/Exported image 20260724102159-3.png|Same Region Different AZ RegionAZ RegionAZ useast1...]]  

## Multi AZ (Disaster Recovery)

SYNC replication

- One DNS name: automatic app failover to standby increasing avilability / CNAME change
- No manual intervention in apps
- Not used for scaling

![[Attachments/Cloud/Amazon Relational Database Service (RDS)/Exported image 20260724102203-4.png|Application writes reads One DNS name automatic fa...]]  

### Single AZ to Multi AZ

Zero down time

- Snapshot taken
- New DB restored from snapshot in new AZ
- synchronization established between two databases

![[Attachments/Cloud/Amazon Relational Database Service (RDS)/Exported image 20260724102205-5.png|RDS DB Standby DB instance M S SYNC Replication sn...]]
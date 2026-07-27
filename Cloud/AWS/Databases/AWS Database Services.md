---
type: concept
domain: cloud
status: imported
aliases:
  - Shared AWS Database Features
---

# AWS Database Services

## Backup

Automated Backup: Daily full backup of the database

- Transaction logs are backed-up by RDS every 5 minutes
- Restore to any point in time
- 1 to 35 days retention

Manual Backup: Manually triggered by user

- Retention of backup as long as you want
 
Not used databases should be snapshot & restored (cost effective) instead of stopped storage
 
## Restore

Restoring a RDS / Aurora backup or a snapshot creates a new database
 
### MySQL RDS database / MySQL Aurora Cluster from S3

- Create backup of on-premise database (Percona XtraBackup for Aurora)
- store on Amazon S3 (object storage)
- restore the backup file onto a new (RDS instance/Aurora Cluster) running MySQL
 
## Security

At-rest Encryption: AWS KMS for Database Master & Replicas  
In-Flight Encryption: TLS-ready by default, AWS TLS root certificate client side  
IAM DB authentication: IAM roles to connect to database  
Application  
↓  
IAM Credentials  
↓  
Temporary Auth Token  
↓  
RDS
 
Security groups: Control network access to RDS/Aurora DB  
Audit logs enabled to send to CloudWatch
 
## Proxy

Fully managed database proxy for RDS

- Allows apps to pool and share DB connections established with database
- Improve database efficiency, minimize open connections
- serverless, highly available
- Enforce IAM authentication for DB, securely store credentials in AWS secrets manager
- Never publicly accessible
 ![[Attachments/Cloud/AWS Database Services/Exported image 20260724102151-0.png|RDS Proxy VPC Lambda functions . ... Private subne...]]  

## Specialty Databases

### OpenSearch

Successor to Amazon ElasticSearch

- Search any field, even partially match
- Common to complement another database
- Managed Cluster, Serveless Cluster modes
- Does not natively support SQL
- Deployments
    - Multi-AZ: high avilability + automatic failover
    - Kibana: Full dashboard capabilities vs OpenSearch Dashboards
    - Storage: Instance store vs EBS for different performance needs
 
### Amazon Neptune

Fully managed Graph database

- Popular graph dataset: Social network
- 3 AZ, 15 Replicas / Highly available
 
### Amazon DocumentDB

AWS implementation of MongoDB (NoSQL database)

- Used to store, query, and index JSON data
- similar deployment concepts as Aurora
- Fully managed, highly available replication across 3 AZ
 
### Amazon Timestream

Fully managed scalable serverless time series database

- Automatic scale
- Store analyze trillions of events per day
 
### Amazon Keyspaces

A managed Apache Cassandra(open-source NoSQL distributed database)-compatible database service

- Serverless, Scalable, Highly available, fully managed by AWS
 
### QLDB

Ledger database with immutable and cryptographically verifiable transaction log
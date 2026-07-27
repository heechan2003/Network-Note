---
type: concept
domain: cloud
status: imported
aliases:
  - Analytics
  - AWS Analytics
---

# AWS Analytics Services

## Big Data Ingestion Pipeline

![[Attachments/Cloud/AWS Analytics Services/Exported image 20260724101841-0.png|loT Devices Pull data Realtime Reporting Every 1 m...]]  

## EMR (Elastic MapReduce)

A managed cluster platform that simplifies running big data frameworks (Spike, Hive, Hadoop)

- Clusters can be made of hundreds of EC2 instances
- data processing, machine learning, web indexing, big data...
- ephemeral, S3, EBS volumes
 
### Node Types

Master: Manages cluster coordination and job distribution  
Core: Run tasks and stores HDFS data persistently / Core for data storage  
Task: Runs tasks only without data storage / Additional compute capacity
 
## QuickSight

A fully managed, serverless Business Intelligence (BI) Service to create interactive dashboards

![[Attachments/Cloud/AWS Analytics Services/Exported image 20260724101842-1.png|Data Sources AWS Services teradata. 7 QuickSight O...]]  

## Glue

A serverless data integration service that make easy to discover prepare and combine data for analytics

- Managed extract, transform and load (ETL) service
- prepare and transform data for analytics

![[Attachments/Cloud/AWS Analytics Services/Exported image 20260724101847-2.png|S3 Bucket Glue ETL Amazon Extract Load Amazon RDS ...]]  

Data Catalog: Metadata repository and schema management  
Crawlers: Automatic schema discovery and population, scans data sources and populates data catalog  
ETL Jobs: Data transformation using Spark or Python

- Job bookmark: keeps track of the last processed data, allowing succeeding jobs to run only to process new data

DataBrew: Visual data preparation without coding
 
## Lake Formation

A service that allows you to set up a secure data lake in days instead of months

- Data Lake: Central place to have all data for analytic purposes
- Discover, cleanse, transform, and ingest data into Data Lake
- Automates many complex manual steps and de-duplicate
- Fine-grained access: Column/row/cell level permissions vs basic IAM
- Cross-Account sharing: Centralized governance vs individual permissions
- Governed Tables: ACID transactions vs standard S3 storage
- Data Discovery: Automated cataloging vs manual management

![[Attachments/Cloud/AWS Analytics Services/Exported image 20260724101848-3.png|Data Sources Athena Source Crawlers Amazon S3 ETL ...]]  

## Kinesis Data Analytics

Real-time stream processing with SQL or Apache Flink

### Managed Service for Apache Flink

A serverless service used to transform and analyze streaming data in real time

![[Attachments/Cloud/AWS Analytics Services/Exported image 20260724101850-4.png|Kinesis Data Streams Flink Amazon MSK Apache Kafka...]]  

## Amazon MSK (Managed Streaming for Apache Kafka)

A fully managed service that makes it easy to build and run applications that use Apache Kafka to process streaming data

- Allows to create, update, delete clusters
- Protocols: 1Broker scaling and Stroage scaling

![[Attachments/Cloud/AWS Analytics Services/Exported image 20260724101851-5.png|MSK Cluster EMR Kinesis S3 Broker 2 replication lo...]]  

## Data Exchange

Marketplace for Data / Companies can

- Sell datasets
- Buy Datasets
- Subscribe to Datasets
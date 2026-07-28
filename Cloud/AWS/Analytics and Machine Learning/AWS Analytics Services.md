---
type: concept
domain: cloud
status: imported
aliases:
  - Analytics
  - AWS Analytics
sources:
  - https://docs.aws.amazon.com/emr/
  - https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-master-core-task-nodes.html
  - https://docs.aws.amazon.com/glue/latest/dg/glue-version-support-policy.html
  - https://docs.aws.amazon.com/lake-formation/latest/dg/what-is-lake-formation.html
  - https://docs.aws.amazon.com/managed-flink/latest/java/what-is.html
  - https://docs.aws.amazon.com/kinesisanalytics/latest/dev/discontinuation.html
---

# AWS Analytics Services

## Big Data Ingestion Pipeline

![[Attachments/Cloud/AWS Analytics Services/Exported image 20260724101841-0.png|loT Devices Pull data Realtime Reporting Every 1 m...]]

## EMR (Elastic MapReduce)

A family of managed platforms for big-data frameworks such as Apache Spark,
Hive, Hadoop, and Trino. Deployment options include EMR on EC2, EMR on EKS, and
EMR Serverless.

- Common uses include large-scale data processing, analytics, machine learning,
  and web indexing.
- Storage can include S3, HDFS on EC2 instance store or EBS, and service- or
  framework-specific storage.

### Node Types

Primary: manages cluster coordination and job distribution.
Core: runs tasks and stores HDFS data. Removing core nodes can cause data loss.
Task: runs compute tasks without storing HDFS data.

## QuickSight

Quick Sight is the business-intelligence capability within Amazon Quick. It
connects to data, supports direct queries or the SPICE in-memory engine, and
publishes interactive dashboards and reports.

![[Attachments/Cloud/AWS Analytics Services/Exported image 20260724101842-1.png|Data Sources AWS Services teradata. 7 QuickSight O...]]

## Glue

A serverless data-integration service for discovering, preparing, and combining
data for analytics, machine learning, and application development.

- Managed extract, transform and load (ETL) service
- prepare and transform data for analytics

![[Attachments/Cloud/AWS Analytics Services/Exported image 20260724101847-2.png|S3 Bucket Glue ETL Amazon Extract Load Amazon RDS ...]]

Data Catalog: Metadata repository and schema management
Crawlers: Automatic schema discovery and population, scans data sources and populates data catalog
ETL jobs: transformations using supported Spark, Ray, or Python shell runtimes.
Glue runtime versions have support and end-of-life dates, so jobs should use a
currently supported version.

- Job bookmarks track already processed data for supported sources and
  transformations; behavior depends on the job and source.

DataBrew: Visual data preparation without coding

## Lake Formation

AWS Lake Formation centralizes permissions and governance for data lakes and
AWS Glue Data Catalog resources.

- Data remains in storage such as S3; Lake Formation coordinates permissions,
  registration, and integrated-service access rather than replacing storage.
- Supports database-, table-, column-, row-, and cell-level controls where the
  consuming service supports them.
- Supports cross-account and cross-Region sharing through Data Catalog resource
  links and AWS Resource Access Manager integrations.
- Supports tag- and attribute-based approaches for scalable access control.

![[Attachments/Cloud/AWS Analytics Services/Exported image 20260724101848-3.png|Data Sources Athena Source Crawlers Amazon S3 ETL ...]]

## Amazon Managed Service for Apache Flink

Fully managed Apache Flink for stateful, real-time stream processing with Java,
Python, Scala, and SQL. It was formerly called Amazon Kinesis Data Analytics for
Apache Flink.

Kinesis Data Analytics for SQL applications was discontinued: new applications
were blocked on October 15, 2025, and AWS began deleting applications on
January 27, 2026. Use Managed Service for Apache Flink for current designs.

![[Attachments/Cloud/AWS Analytics Services/Exported image 20260724101850-4.png|Kinesis Data Streams Flink Amazon MSK Apache Kafka...]]

## Amazon MSK (Managed Streaming for Apache Kafka)

A fully managed service that makes it easy to build and run applications that use Apache Kafka to process streaming data

- Provides provisioned and serverless cluster options, broker and storage
  scaling, encryption, monitoring, and compatibility with supported Apache
  Kafka APIs.

![[Attachments/Cloud/AWS Analytics Services/Exported image 20260724101851-5.png|MSK Cluster EMR Kinesis S3 Broker 2 replication lo...]]

## Data Exchange

A service for subscribing to and providing third-party data products through
AWS.

- Providers publish supported data products.
- Subscribers discover, subscribe to, and consume products subject to their
  agreements and entitlement.

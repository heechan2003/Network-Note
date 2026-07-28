---
type: concept
domain: cloud
status: reviewed
aliases:
  - Athena
sources:
  - https://docs.aws.amazon.com/athena/latest/ug/what-is.html
  - https://docs.aws.amazon.com/athena/latest/ug/federated-queries.html
---

# Amazon Athena

Amazon Athena is a serverless interactive analytics service. Athena SQL queries
data in S3 using Trino-compatible SQL, and federated connectors can query
supported external sources. Athena also supports serverless Apache Spark.

- Define or discover table metadata, commonly in the AWS Glue Data Catalog, and
  query the underlying data without loading it into an Athena database.
- SQL can be billed by data scanned or through provisioned-capacity options.
  Spark has its own capacity-based pricing.

![[Attachments/Cloud/Amazon Athena/Exported image 20260724101837-0.png|load data S3 Bucket Query Analyze Amazon Athena Re...]]

## Columnar Format (Parquet / ORC)

Columnar formats such as Parquet and ORC reduce scanned data and often improve
performance when queries select only needed columns.

## Partition Datasets

Partition data using meaningful keys such as date or Region so queries can
prune irrelevant locations. Excessive or poorly maintained partitions can
increase planning overhead; partition projection can avoid cataloging every
partition for suitable layouts.

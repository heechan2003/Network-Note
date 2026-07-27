---
type: concept
domain: cloud
status: imported
aliases:
  - Redshift
---

# Amazon Redshift

Fully managed, petabyte-scale Data Warehouse service

- Based on PostgreSQL
- OLAP - Online Analytical processing (analytics and data warehousing) / Not OLTP
 
## Architecture

### Columnar storage

Redshift stores data in columns

- Traditional databases store data in rows
 
### Massively Parallel Processing (MPP)

Redshift runs on a cluster of servers
 
**Redshift Cluster**

![[Attachments/Cloud/Amazon Redshift/Exported image 20260724102245-0.png|SELECT COUNT , ... Query FROM MY_TABLE GROUP BY .....]]

Leader Node: Query planning, results aggergation  
Compute Node: Node for performing queries, send result to leader
 
### Redshift RA3 Nodes

Older node classes tied computer performance directly to storage capacity

- introduces Redshift Managed Storage (RMS), allows to scale compute and storage completely independently
    - Hot data on local SSD, Cold data on S3
 
## Redshift Federated Query

Allows to run SQL queries across data stored in relational, non-relational, object, and custom data sources

- Uses Data Source Connectors that run on AWS Lambda to run Federated Queries
- Store results back in Amazon S3

![[Attachments/Cloud/Amazon Redshift/Exported image 20260724102249-1.png|Amazon Athena S3 Bucket Lambda Data Source ElastiC...]]  

## Redshift Spectrum

Allows to run Redshift SQL queries directly against exabytes of unstructured raw data sitting in Amazon S3 without loading it into the Redshift cluster first

![[Attachments/Cloud/Amazon Redshift/Exported image 20260724102251-2.png|1 SELECT COUNT , Query FROM S3.EXT_TABLE GROUP BY ...]]
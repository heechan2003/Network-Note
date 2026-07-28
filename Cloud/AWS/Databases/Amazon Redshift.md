---
type: concept
domain: cloud
status: reviewed
aliases:
  - Redshift
sources:
  - https://docs.aws.amazon.com/redshift/latest/dg/federated-overview.html
  - https://docs.aws.amazon.com/redshift/latest/dg/c-spectrum-overview.html
  - https://docs.aws.amazon.com/redshift/latest/dg/c-spectrum-data-files.html
---

# Amazon Redshift

Managed data warehouse service available through provisioned clusters and
Redshift Serverless.

- Its SQL interface has PostgreSQL origins and compatibility, but Redshift is
  not a general-purpose PostgreSQL database and differs in features and
  behavior
- Designed primarily for online analytical processing (OLAP), analytics, and
  data warehousing rather than transactional OLTP workloads

## Architecture

### Columnar storage

Redshift stores data in columns

- Traditional databases store data in rows

### Massively Parallel Processing (MPP)

Redshift runs on a cluster of servers

**Redshift Cluster**

![[Attachments/Cloud/Amazon Redshift/Exported image 20260724102245-0.png|SELECT COUNT , ... Query FROM MY_TABLE GROUP BY .....]]

Leader node: Query planning and result aggregation in a provisioned cluster.

Compute node: Performs query work and returns intermediate results

### Redshift RA3 Nodes

Older node classes tie compute capacity more closely to local storage capacity.

- RA3 uses Redshift Managed Storage so compute and managed storage can scale
  more independently
- Frequently accessed data can be cached on local SSD while managed data is
  stored durably in Amazon S3-backed storage

## Redshift Federated Query

Queries supported live relational databases through external schemas and can
join that data with Redshift and S3 data.

- Current supported operational sources include RDS and Aurora PostgreSQL and
  MySQL-compatible databases, subject to version and Region requirements
- Redshift pushes eligible predicates to the remote database and retrieves
  result rows; it does not use arbitrary Lambda data-source connectors
- Federated queries are read-only against the external source and do not
  automatically store their results in S3

![[Attachments/Cloud/Amazon Redshift/Exported image 20260724102249-1.png|Amazon Athena S3 Bucket Lambda Data Source ElastiC...]]

## Redshift Spectrum

Queries supported structured and semi-structured file formats in Amazon S3
through external tables without first loading them into local Redshift tables.
Files, schemas, catalogs, permissions, formats, and Region placement must meet
Spectrum requirements.

![[Attachments/Cloud/Amazon Redshift/Exported image 20260724102251-2.png|1 SELECT COUNT , Query FROM S3.EXT_TABLE GROUP BY ...]]

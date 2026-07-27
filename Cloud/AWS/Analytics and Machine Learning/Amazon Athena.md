---
type: concept
domain: cloud
status: imported
aliases:
  - Athena
---

# Amazon Athena

Serverless, Interactive query Service that allows data analysis directly in Amazon S3 using standard SQL

- Point Athena at an S3 bucket containing raw files, Write standard query and Athena scans files on the fly, returns answer
- Pay per Terabyte of data scanned

![[Attachments/Cloud/Amazon Athena/Exported image 20260724101837-0.png|load data S3 Bucket Query Analyze Amazon Athena Re...]]  

## Columnar Format (Parquet / ORC)

Use Columnar data for cost-savings (less scan)
 
## Partition Datasets

Organize S3 files into a date-based folder structure
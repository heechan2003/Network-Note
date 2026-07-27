# Athena

Serverless, Interactive query Service that allows data analysis directly in Amazon S3 using standard SQL

- Point Athena at an S3 bucket containing raw files, Write standard query and Athena scans files on the fly, returns answer
- Pay per Terabyte of data scanned

![load data S3 Bucket Query Analyze Amazon Athena Re...](Exported%20image%2020260724101837-0.png)  

### Columnar Format (Parquet / ORC)

Use Columnar data for cost-savings (less scan)
 
### Partition Datasets

Organize S3 files into a date-based folder structure
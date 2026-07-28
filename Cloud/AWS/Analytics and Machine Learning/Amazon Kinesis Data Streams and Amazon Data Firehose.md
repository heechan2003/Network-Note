---
type: concept
domain: cloud
status: imported
aliases:
  - Kinesis
  - Kinesis Data Streams
  - Amazon Data Firehose
sources:
  - https://docs.aws.amazon.com/streams/latest/dev/working-with-streams.html
  - https://docs.aws.amazon.com/streams/latest/dev/service-sizes-and-limits.html
  - https://docs.aws.amazon.com/firehose/latest/dev/
  - https://docs.aws.amazon.com/firehose/latest/dev/basic-deliver.html
---

![[Attachments/Cloud/Amazon Kinesis Data Streams and Amazon Data Firehose/Exported image 20260724102130-0.png|Kinesis Data Streams vs Amazon Data Firehose Kines...]]

# Amazon Kinesis Data Streams and Amazon Data Firehose

Kinesis Data Streams is a durable, real-time data-streaming service for
producers and custom consumers.

- Provisioned mode scales by shards. A shard currently supports 1 MB/s and
  1,000 records/s for writes and 2 MB/s for shared-throughput reads; enhanced
  fan-out gives registered consumers dedicated read throughput.
- On-demand modes manage capacity automatically, while still exposing shards
  and per-shard limits.
- Default retention is 24 hours and can be increased to 365 days. Individual
  records cannot be deleted before expiry, though the entire stream can be
  deleted.
- Consumers must handle retries and duplicate processing according to their
  delivery design.

![[Attachments/Cloud/Amazon Kinesis Data Streams and Amazon Data Firehose/Exported image 20260724102132-1.png|Realtime data Consumers Application Click Streams ...]]

## Amazon Data Firehose

Amazon Data Firehose is a fully managed delivery service that buffers,
optionally transforms, and delivers streaming data to supported destinations.
It was formerly named Amazon Kinesis Data Firehose.

- It scales delivery capacity automatically within service quotas and does not
  expose shards for customers to manage.

![[Attachments/Cloud/Amazon Kinesis Data Streams and Amazon Data Firehose/Exported image 20260724102133-2.png|Amazon Data Firehose 3rdparty Partner Destinations...]]

### Buffer Rule

Firehose is near-real-time rather than record-at-a-time: most destinations use
buffer-size and buffer-interval hints. Delivery is generally at least once, so
some destination paths can receive duplicates.

### Destinations

- Amazon S3 and Apache Iceberg tables
- Amazon Redshift, through an intermediate S3 delivery
- Amazon OpenSearch Service and OpenSearch Serverless
- Snowflake, Splunk, supported partner endpoints, and custom HTTP endpoints

---
type: concept
domain: cloud
status: imported
aliases:
  - ElastiCache
sources:
  - https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/SelectEngine.html
  - https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/backups.html
  - https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/auth-iam.html
  - https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/in-transit-encryption.html
---

# Amazon ElastiCache

Managed in-memory caches using Valkey, Redis OSS, or Memcached.

- In-memory caching provides high throughput and low latency
- Can reduce load on databases for read-intensive workloads
- An external session cache can help application instances remain stateless,
  but using ElastiCache does not by itself make an application stateless

## DB Cache

With a cache-aside pattern, an application checks ElastiCache first. On a cache
miss it reads the database and stores an appropriate value in the cache.

- Use expiry and invalidation strategies appropriate to the application's
  consistency requirements

![[Attachments/Cloud/Amazon ElastiCache/Exported image 20260724102226-0.png|Amazon ElastiCache Cache hit Cache miss applicatio...]]

### Lazy Loading

All the read data is cached, data can become stale in cache

## User Session Store

- A user logs in through one application instance
- The application writes session data to ElastiCache
- A later request reaches another application instance
- That instance retrieves the shared session state

![[Attachments/Cloud/Amazon ElastiCache/Exported image 20260724102227-1.png|Write session application Amazon ElastiCache Retri...]]

## Valkey and Redis OSS

![[Attachments/Cloud/Amazon ElastiCache/Exported image 20260724102229-2.png|Replication R R]]

- Replication groups can use multiple Availability Zones and automatic failover
- Read replicas can scale reads and act as failover targets
- Snapshots support backup and restore, but a cache should not be treated as
  the only durable system of record
- Both engines support sets
- Sorted sets keep unique members ordered by score, with a deterministic
  tie-break order for equal scores
![[Attachments/Cloud/Amazon ElastiCache/Exported image 20260724102230-3.png|ElastiCache for Redis 8 1 8 ER 2 ElastiCache 8 for...]]

## Memcached

![[Attachments/Cloud/Amazon ElastiCache/Exported image 20260724102234-4.png|EM sharding M]]

- Multi-node partitioning of data
- Node-based Memcached has no replication-based automatic failover
- It is non-persistent and a node loss can lose cached data
- Snapshot and restore are supported for Serverless Memcached, not node-based
  Memcached
- Multi-threaded architecture

## Cache Security

- IAM controls ElastiCache management APIs for all engines
- Data-plane IAM authentication is available for Valkey 7.2+ and Redis OSS
  7.0+ and requires TLS
- Valkey and Redis OSS can also use AUTH tokens or role-based access control
  (RBAC)
- Security groups restrict network paths; enable supported at-rest encryption
  and TLS as required
- Memcached 1.6.12+ supports TLS in eligible VPC deployments, but does not use
  Valkey/Redis AUTH or RBAC

![[Attachments/Cloud/Amazon ElastiCache/Exported image 20260724102235-5.png|EC2 Security group EC2 Client SSL encryption Redis...]]

# ElastiCache

Get managed Redis or Memcached

- cache: in-memory databses with high performance, low latency
- reduce load off of databases for read intensive workloads
- makes app stateless
 
## DB Cache

App queries ElastiCache, if not aviailable, get from RDS, store in ElastiCache

- Cache must have invalidation strategy to make sure only most current data is used

![Amazon ElastiCache Cache hit Cache miss applicatio...](Exported%20image%2020260724102226-0.png)  

### Lazy Loading

All the read data is cached, data can become stale in cache
 
## User Session Store

- User logs into any of app
- app writes session data into ElastiCache
- User hits another instance of our app
- Instance retrieves the data and the user is already logged in

![Write session application Amazon ElastiCache Retri...](Exported%20image%2020260724102227-1.png)  

## Redis

![Replication R R](Exported%20image%2020260724102229-2.png)

- Multi AZ with Auto Failover
- Read Replicas to scale reads and have high availability
- Data durability using AOF persistence
- Backup and restore features
- Redis Supports Sets
- Redis Sorted Sets: Guarantees both unique and element ordering
    - Each time new element is added its ranked in real time, then added in correct order
![ElastiCache for Redis 8 1 8 ER 2 ElastiCache 8 for...](Exported%20image%2020260724102230-3.png)
 
## Memcahced

![EM sharding M](Exported%20image%2020260724102234-4.png)

- Multi-node partitioning of data
- No high availability (replication)
- Non persistent
- Backup and restore (Serverless)
- Multi-threaded architecture
 
## Cache Security

- IAM authentication for Redis, AWS API-level security
- Redis AUTH: Set password/token when Redis cluster created, Support SSL in flight encryption
- Memcached: Supports SASL-based authentication

![EC2 Security group EC2 Client SSL encryption Redis...](Exported%20image%2020260724102235-5.png)
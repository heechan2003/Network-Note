![Kinesis Data Streams vs Amazon Data Firehose Kines...](Exported%20image%2020260724102130-0.png)  

# Kinesis Data Stream

Custom-built stream where you collect data and process it immediately

- Shard Mechanic: Streams are made of shards, shards define scale. One shard gives 1MB/sec input and 2MB/sec output
    - Scale up: split shards
    - Scale down: merge shards
- Data retention: Can't be deleted from Kinesis until expired (24 hrs up to 365 days)

![Realtime data Consumers Application Click Streams ...](Exported%20image%2020260724102132-1.png)  

# Amazon Data Firehouse

Completely managed, serverless pipe designed to dump straming data directly into a storage destination

- No shards: Scales automatically, no management needed

![Amazon Data Firehose 3rdparty Partner Destinations...](Exported%20image%2020260724102133-2.png)  

### Buffer Rule

Firehouse not purely real time. Groups data into batches based on buffer size or a buffer time
 
### Destinations

S3  
Redshift  
OpenSearch  
Third party HTTP tool
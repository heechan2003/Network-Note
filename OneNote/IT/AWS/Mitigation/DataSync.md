# DataSync

Migration and Synchronization tool designed to move massive amounts of data as fast as internet or Direct Connect line allows

- can synchronize to S3, EFS, FSx
 
## Operation

Agent: To use DataSync with on-premises storage, must install DataSync agent in local environment  
Task: Configure Task that defines the source and the destination  
Protocol: DataSync uses a custom, purpose-built network protocol that is much faster than standard NFS or SMB

- Uses multi-threading and incremental tranfsers
 ![Region OnPremises AWS Storage Resources NFS or SMB...](Exported%20image%2020260724102553-0.png)  

### Transfer between AWS storage Services

![Amazon S3 Amazon S3 7 Amazon EFS AWS DataSync Amaz...](Exported%20image%2020260724102555-1.png)
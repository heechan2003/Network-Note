---
type: concept
domain: cloud
status: imported
aliases:
  - DataSync
---

# AWS DataSync

Migration and Synchronization tool designed to move massive amounts of data as fast as internet or Direct Connect line allows

- can synchronize to S3, EFS, FSx
 
## Operation

Agent: To use DataSync with on-premises storage, must install DataSync agent in local environment  
Task: Configure Task that defines the source and the destination  
Protocol: DataSync uses a custom, purpose-built network protocol that is much faster than standard NFS or SMB

- Uses multi-threading and incremental tranfsers
 ![[Attachments/Cloud/AWS DataSync/Exported image 20260724102553-0.png|Region OnPremises AWS Storage Resources NFS or SMB...]]  

### Transfer between AWS storage Services

![[Attachments/Cloud/AWS DataSync/Exported image 20260724102555-1.png|Amazon S3 Amazon S3 7 Amazon EFS AWS DataSync Amaz...]]
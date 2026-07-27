---
type: concept
domain: cloud
status: imported
aliases:
  - EFS
  - Elastic File System
---

# Amazon Elastic File System (EFS)

Managed NFS (Network File System) that can be mounted on many EC2

- Works with EC2 instances in multi-AZ
- High availability, scalable (scales automatically) and expensive
- Content management, web serving, data charing, Wordpress
- Uses security group to control access to EFS
- Compatile with Linux based AMI (POSIX file system)
- KMS encryption

![[Attachments/Cloud/Amazon Elastic File System (EFS)/Exported image 20260724102745-0.png|useast1a useast1b useast1c EC2 Instances EC2 Insta...]]  

## Performace

**EFS scale**: 1000s if current NFS clients, 10GB+/s throughput  
**Performance Mode**

- General purpose (default) - latency sensitive use cases
- Max I/O - higher latency, throughput highly parallel

**Throughput Mode**

- Bursting - 1TB = 50MiB/s + burst of up to 100MiB/s
- Provisioned - Set throught regardless of storage size
- Elastic - automatically scales throughput up or down based on workload
 
## Stroge Classes

![[Attachments/Cloud/Amazon Elastic File System (EFS)/Exported image 20260724102747-1.png|000 000 000 000 no access 000 for 60 days EFS Stan...]]  

**Standard:** Frequently accessed files  
**Infrequent Access (EFS-IA):** Cost to retrieve files, lower price to store  
**Archive:** Rarely accessed data, 50% cheaper
 
**Availability and Durability**

- Standard: Multi-AZ, great for production
- One Zone: One AZ, graeat for dev backup, enabled by default, compatible with IA
 
### Lifecycle Management

Automatic movement of files to lower-cost storage classes

- Doesnt delete objects, only move files
- Only up to 1 year
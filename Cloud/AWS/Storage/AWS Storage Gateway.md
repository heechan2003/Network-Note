---
type: concept
domain: cloud
status: imported
aliases:
  - Storage Gateway
---

# AWS Storage Gateway

Bridge Service that connects on-premises data center to virtually unlimited cloud storage while keeping local cache for speed

![[Attachments/Cloud/AWS Storage Gateway/Exported image 20260724102537-0.png|OnPremises aws AWS Cloud NFSSMB 4 Usergroup file s...]]  

## S3 File Gateway

Configured S3 buckets are accessible using the NFS and SMB protocol

- Most recently used data cached in the file gateway

![[Attachments/Cloud/AWS Storage Gateway/Exported image 20260724102539-1.png|Corporate AWS Cloud aws Data Center HTTPS S3 Stand...]]  

## Volume Gateway

Block storage using iSCSI protocol backed by S3

- Backed by EBS snapshots which help restore on-premises volumes
- Cached Volume: Low latency access to most recent data
    - Primary Copy: Amazon S3
    - Local Copy: Recently accessed data kept on-premises
- Stored Volume: Entire dataset is on premise, scheduled backup to S3
    - Primary Copy: On-premises
    - Cloud Copy: Asynchronous Backups (EBS snapshots) in S3

![[Attachments/Cloud/AWS Storage Gateway/Exported image 20260724102540-2.png|Corporate aws AWS Cloud Data Center Region iSCSI H...]]  

## Tape Gateway

Backup process using physical tapes

- Virtual Tape Library backed by Amazon S3 Glacier
- Backup data using exsiting tape-based processes (and iSCSI interface)

![[Attachments/Cloud/AWS Storage Gateway/Exported image 20260724102546-3.png|Corporate aws AWS Cloud Data Center Region Media i...]]
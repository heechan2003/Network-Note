# Storage Gateway

Bridge Service that connects on-premises data center to virtually unlimited cloud storage while keeping local cache for speed

![OnPremises aws AWS Cloud NFSSMB 4 Usergroup file s...](Exported%20image%2020260724102537-0.png)  

## S3 File Gateway

Configured S3 buckets are accessible using the NFS and SMB protocol

- Most recently used data cached in the file gateway

![Corporate AWS Cloud aws Data Center HTTPS S3 Stand...](Exported%20image%2020260724102539-1.png)  

## Volume Gateway

Block storage using iSCSI protocol backed by S3

- Backed by EBS snapshots which help restore on-premises volumes
- Cached Volume: Low latency access to most recent data
    - Primary Copy: Amazon S3
    - Local Copy: Recently accessed data kept on-premises
- Stored Volume: Entire dataset is on premise, scheduled backup to S3
    - Primary Copy: On-premises
    - Cloud Copy: Asynchronous Backups (EBS snapshots) in S3

![Corporate aws AWS Cloud Data Center Region iSCSI H...](Exported%20image%2020260724102540-2.png)  

## Tape Gateway

Backup process using physical tapes

- Virtual Tape Library backed by Amazon S3 Glacier
- Backup data using exsiting tape-based processes (and iSCSI interface)

![Corporate aws AWS Cloud Data Center Region Media i...](Exported%20image%2020260724102546-3.png)
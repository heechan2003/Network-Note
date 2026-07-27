---
type: concept
domain: cloud
status: imported
aliases:
  - EBS
  - Elastic Block Store
---

# Amazon Elastic Block Store (EBS)

EBS volume is a network drive that is attached to instances while they run

- Allows intances to persist data even after termination
- Mounted to one instance at a time (CCP level)
- Bound to specific AZ
- Have provisioned capacity in GBs, billed by size

![[Attachments/Cloud/Amazon Elastic Block Store (EBS)/Exported image 20260724102657-0.png|USEAST1A USEAST1B TT EBS EBS EBS EBS EBS 10 GB 100...]]  

## Delete on Termination

Controls EBS behavior when EC2 instance terminates

- Root EBS volume deleted by default
- Any other attached volume not delete by default
 
## EBS Snapshot

![[Attachments/Cloud/Amazon Elastic Block Store (EBS)/Exported image 20260724102658-1.png|USEAST1A USEAST1B EBS Snapshot 4 EBS snapshot rest...]]

Backup of EBS volume at a point in time

- Recommended to detach volume first before creating snapshot
- Used for copying snapshots across AZ or Region
 
### EBS Snapshot Archive

Move snapshot to archive tier 75% cheaper

- Takes 24 - 72 hours to restore from archive
 
### EBS Recycle Bin

Setup rules to retain deleted snapshots, recover from accidental deletion
 
### Fast Snapshot Restore (FSR)

Force full initialization of snapshot to have no latency on the first use, expensive
 
### DLM (Daily Lifecycle Manager)

Automatic EBS snapshot scheduler
 
**Example**  
Policy:  
Take snapshot every day  
Keep for 30 days  
Delete older snapshots
 
## EBS Volume Types

gp2/gp3 (SSD): General purpose SSD volume balancing price and performance

- Default / App servers
- gp3 tops out at 16000 IOPS
- Can be used to boot os
- 1GB - 16TiB  
io1/io2 Block Express (SSD) / Provisioned IOPS volume: Highest-performance SSD volume for mission critical workloads

- Databases / Multi-Attach
- Can be used to boot OS
- Max iOPS 32000, 50:1 on GiB
- io1: 4GiB - 16TiB / io2: 4GiB - 64TiB
- **Multi Attach:** io1/io2 family, attach same EBS volume to multiple EC2 instances in the same AZ, all instances have full read & write permissions on the volume, achieve high availability, max 16 instances

![[Attachments/Cloud/Amazon Elastic Block Store (EBS)/Exported image 20260724102700-2.png|Availability Zone 1 io2 volume with MultiAttach]]  

st1 (HDD): Low cost HDD volume desgined for frequently accessed

- Big data / Throughput
 
sc1 (HDD): Lowest cost HDD volume designed for less frequently accessed workload

- Infrequent / Cheapset
 
## EBS Encryption

Encrypted EBS volume Data at rest / Data in flight / Snapshots / All volumes from snapshot are encrypted

- Has minimal impact on latency
- Integrated with KMS
 
### Volume Encryption

- Create EBS snapshot of unencrypted volume
- Encrypt the EBS snapshot (using copy)
- Create new EBS volume from the snapshot (volume will also be encrypted)
- Attach the encrytped volume to the original instance
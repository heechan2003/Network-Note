---
type: concept
domain: cloud
status: imported
aliases:
  - FSx
---

# Amazon FSx

3rd party high-performance file systems on AWS

- Fully managed service
- All types support Encryption at rest (KMS) and encryption in transit
 
## FSx for Windows (File Server)

Built on Window Server

- Supports NTFS and SMB
- Integrates directly with Microsoft Active Directory (self-managed or AWS managed)
- Deployment: Supports Multi-AZ and DFS (Distributed File System)
 
## FSx for Lustre

Designed to pull data from S3, process and write result back to S3

- Supports POSIX
- High Performance file system for HPC, ML, and large-scale analytics
 
### Storage Types

Scratch: Temporary Storage, no replication

- Server fails, data lost

Persistent: Long term storage, replicated within same AZ

![[Attachments/Cloud/Amazon FSx/Exported image 20260724102741-0.png|ISTRIBUTION Stephane Maarek www.datacumulus. F Reg...]]  

## FSx for NetAPP ONTAP

Only system that supports NFS (Linux Shared Folder), SMB (Windows shared folder) and iSCSI (block storage) simultaenously

- Hybrid Cloud: Best for companies already using NetApp on-premises, use SnapMirror to replicate data to AWS for disaster recovery
- Cost saving: Supports data compression and deduplication out of the box
 
## FSx for OpenZFS

Managed OpenZFS file system on AWS, Migrating ZFS-based Linux Servers

- Low latency
- NFS protocol
- Uses snapshots
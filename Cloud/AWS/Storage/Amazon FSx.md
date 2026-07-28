---
type: concept
domain: cloud
status: imported
aliases:
  - FSx
sources:
  - https://docs.aws.amazon.com/fsx/
  - https://docs.aws.amazon.com/fsx/latest/WindowsGuide/supported-fsx-clients.html
  - https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/supported-fsx-clients.html
---

# Amazon FSx

Amazon FSx is a family of managed file-system services based on Windows File
Server, Lustre, NetApp ONTAP, and OpenZFS.

- All four services encrypt data at rest. In-transit encryption support and
  configuration depend on the file system, protocol, client, and deployment.

## FSx for Windows File Server

Built on Windows Server.

- Provides SMB file shares and Windows features such as NTFS ACLs.
- Integrates with AWS Managed Microsoft AD or a self-managed Microsoft Active
  Directory.
- Supports Single-AZ and Multi-AZ deployment options. SMB encryption requires a
  compatible SMB 3.x client and can be enforced.

## FSx for Lustre

High-performance POSIX file systems for HPC, machine learning, media, and
large-scale analytics. FSx for Lustre can link to S3 data repositories.

- Scratch file systems optimize temporary processing; they do not replicate
  data and are not designed for persistent storage.
- Persistent file systems replicate data within the file system's Availability
  Zone and are intended for longer-lived workloads.

### Storage Types

Choose deployment and storage options according to the workload's durability,
availability, throughput, and latency requirements.

![[Attachments/Cloud/Amazon FSx/Exported image 20260724102741-0.png|ISTRIBUTION Stephane Maarek www.datacumulus. F Reg...]]

## FSx for NetApp ONTAP

Managed NetApp ONTAP storage with NFS and SMB file access and iSCSI or supported
NVMe/TCP block access. Protocol availability has deployment and configuration
constraints.

- Supports hybrid workflows and NetApp replication technologies such as
  SnapMirror.
- Supports storage-efficiency features including compression, deduplication,
  and compaction.

## FSx for OpenZFS

Managed OpenZFS file systems for Linux and other NFS-compatible clients.

- Supports NFS access, snapshots, clones, and ZFS data-management features.
- Useful for low-latency workloads and migrations from ZFS-based or other
  NFS-based file servers.

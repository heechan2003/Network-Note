---
type: concept
domain: cloud
status: imported
aliases:
  - DataSync
sources:
  - https://docs.aws.amazon.com/datasync/latest/userguide/what-is-datasync.html
  - https://docs.aws.amazon.com/datasync/latest/userguide/do-i-need-datasync-agent.html
  - https://docs.aws.amazon.com/datasync/latest/userguide/choosing-task-mode.html
---

# AWS DataSync

AWS DataSync is a managed online data-transfer service for moving or
periodically synchronizing data between supported on-premises, edge,
other-cloud, and AWS storage locations.

- Supported locations include Amazon S3, Amazon EFS, Amazon FSx, NFS, SMB,
  HDFS, object storage, and Azure Blob Storage. Valid source/destination
  combinations and feature support vary by location.
- Throughput depends on the source storage, destination storage, dataset,
  network path, task mode, and service quotas. Direct Connect can provide a
  more consistent private path, but does not by itself guarantee a transfer
  rate.

## Operation

**Task:** defines the source, destination, task mode, verification, filtering,
scheduling, bandwidth, and metadata-handling options.

**Agent:** a VM appliance deployed near customer-managed storage. Most
on-premises transfers require one, but many AWS-to-AWS and supported
cloud-object-storage transfers do not. Check the transfer pair rather than
assuming an agent is always required.

**Transfer behavior:** DataSync can copy only changed data on later task runs
and can verify data integrity. Its agent reads or writes local storage through
the storage protocol, such as NFS or SMB, while DataSync optimizes transfer
over the network.

![[Attachments/Cloud/AWS DataSync/Exported image 20260724102553-0.png|Region OnPremises AWS Storage Resources NFS or SMB...]]

### Task Modes

- **Enhanced mode:** lists, prepares, transfers, and verifies data in parallel.
  It supports a defined subset of transfer pairs, including S3-to-S3 and
  certain transfers into S3.
- **Basic mode:** supports all DataSync location types, but prepares, transfers,
  and verifies sequentially and is subject to per-task dataset quotas.

A task's mode cannot be changed after the task is created.

### Transfer between AWS storage Services

![[Attachments/Cloud/AWS DataSync/Exported image 20260724102555-1.png|Amazon S3 Amazon S3 7 Amazon EFS AWS DataSync Amaz...]]

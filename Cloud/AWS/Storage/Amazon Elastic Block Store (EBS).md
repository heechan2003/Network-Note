---
type: concept
domain: cloud
status: reviewed
aliases:
  - EBS
  - Elastic Block Store
sources:
  - https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volume-types.html
  - https://docs.aws.amazon.com/ebs/latest/userguide/ebs-creating-snapshot.html
  - https://docs.aws.amazon.com/ebs/latest/userguide/snapshot-archive.html
  - https://docs.aws.amazon.com/ebs/latest/userguide/ebs-encryption.html
  - https://docs.aws.amazon.com/ebs/latest/userguide/snapshot-lifecycle-dlm.html
---

# Amazon Elastic Block Store (EBS)

Amazon EBS provides durable, network-attached block volumes for EC2 instances.

- EBS volumes are created in an Availability Zone and can be attached to
  compatible instances in that same Availability Zone.
- A volume normally attaches to one instance. Supported `io1` and `io2` volumes
  can use Multi-Attach with multiple Nitro-based instances in the same
  Availability Zone.
- Capacity and, for some volume types, performance are provisioned and billed
  independently of the instance.

![[Attachments/Cloud/Amazon Elastic Block Store (EBS)/Exported image 20260724102657-0.png|USEAST1A USEAST1B TT EBS EBS EBS EBS EBS 10 GB 100...]]

## Delete on Termination

Controls EBS behavior when EC2 instance terminates

- The root volume is deleted by default and data volumes are retained by
  default, but `DeleteOnTermination` is configurable for each block-device
  mapping.

## EBS Snapshot

![[Attachments/Cloud/Amazon Elastic Block Store (EBS)/Exported image 20260724102658-1.png|USEAST1A USEAST1B EBS Snapshot 4 EBS snapshot rest...]]

Backup of EBS volume at a point in time

- A snapshot can be taken while the volume remains attached and in use.
- For application-consistent snapshots, pause writes or otherwise quiesce the
  application and file system; AWS recommends stopping an instance before
  snapshotting its root volume.
- Snapshots can create volumes in other Availability Zones, and snapshot copies
  can be made in other Regions.

### EBS Snapshot Archive

Archive infrequently accessed snapshots as full snapshots for up to 75% lower
snapshot storage cost.

- The minimum archive period is 90 days.
- A restore can take up to 72 hours before the snapshot can be used from the
  standard tier.

### EBS Recycle Bin

Set retention rules for deleted snapshots to help recover from accidental
deletion.

### Fast Snapshot Restore (FSR)

Eliminates first-use latency when creating volumes from enabled snapshots.
Fast Snapshot Restore incurs additional charges and has per-Region quotas.

### Amazon Data Lifecycle Manager

Automates creation, retention, copying, archiving, and deletion of EBS
snapshots, and can also automate EBS-backed AMIs.

**Example**
Policy:
Take snapshot every day
Keep for 30 days
Delete older snapshots

## EBS Volume Types

`gp3`/`gp2` (SSD): general-purpose volumes that balance price and performance.

- Common for boot volumes, application servers, and transactional workloads.
- `gp3` supports 1 GiB–64 TiB, up to 80,000 IOPS, and up to 2,000 MiB/s.
- `gp2` supports 1 GiB–16 TiB and up to 16,000 IOPS.

`io2` Block Express/`io1` (SSD): provisioned-IOPS volumes for sustained,
I/O-intensive workloads.

- `io2` supports 4 GiB–64 TiB and up to 256,000 IOPS on supported Nitro
  instances; `io1` supports 4 GiB–16 TiB and up to 64,000 IOPS.
- Both can be boot volumes.
- **Multi-Attach:** supported `io1`/`io2` volumes can attach to as many as 16
  Nitro-based instances in one Availability Zone. The application and file
  system must coordinate concurrent writes; Multi-Attach alone does not provide
  a clustered file system or high availability.

![[Attachments/Cloud/Amazon Elastic Block Store (EBS)/Exported image 20260724102700-2.png|Availability Zone 1 io2 volume with MultiAttach]]

`st1` (HDD): low-cost, throughput-optimized storage for frequently accessed,
large sequential workloads.

- Suitable for big data, data warehouses, and log processing; not a boot volume.

`sc1` (HDD): lowest-cost current-generation EBS volume for less frequently
accessed, throughput-oriented workloads.

- Not a boot volume.

## EBS Encryption

EBS encryption uses symmetric AWS KMS keys and protects data at rest, snapshots,
and data in transit between an instance and its attached EBS storage.

- Volumes created from encrypted snapshots remain encrypted.
- Encryption and decryption occur on the EC2 host.

### Volume Encryption

- Create EBS snapshot of unencrypted volume
- Copy the snapshot and enable encryption, optionally choosing another KMS key.
- Create a new encrypted EBS volume from the encrypted snapshot.
- Replace or attach the new volume after applying the workload's consistency
  and shutdown requirements.

An existing unencrypted EBS volume cannot be encrypted in place.

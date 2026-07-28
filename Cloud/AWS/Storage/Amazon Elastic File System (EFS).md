---
type: concept
domain: cloud
status: reviewed
aliases:
  - EFS
  - Elastic File System
sources:
  - https://docs.aws.amazon.com/efs/latest/ug/features.html
  - https://docs.aws.amazon.com/efs/latest/ug/performance.html
  - https://docs.aws.amazon.com/efs/latest/ug/lifecycle-management-efs.html
---

# Amazon Elastic File System (EFS)

Amazon EFS is a managed, elastic NFS file system for Linux-compatible
workloads. Multiple supported compute clients can access the same file system
through mount targets.

- Regional file systems store data redundantly across multiple Availability
  Zones; One Zone file systems store data within one Availability Zone.
- Capacity grows and shrinks automatically as files are added and removed.
- Common uses include content management, web serving, data sharing, and
  container or serverless workloads that require a shared POSIX file system.
- Mount targets use security groups for network access control. File-system
  policies, POSIX permissions, and EFS access points provide additional access
  controls.
- AWS KMS supports encryption at rest, and TLS can protect NFS traffic in
  transit.

![[Attachments/Cloud/Amazon Elastic File System (EFS)/Exported image 20260724102745-0.png|useast1a useast1b useast1c EC2 Instances EC2 Insta...]]

## Performance

**Performance Mode**

- General Purpose is recommended and provides the lowest per-operation latency.
- Max I/O is a previous-generation mode for highly parallel workloads that can
  tolerate higher latency. It is unavailable for One Zone file systems and
  file systems using Elastic throughput.

**Throughput Mode**

- Elastic (default) automatically scales throughput with workload activity and
  is recommended for spiky or unpredictable access.
- Provisioned sets throughput independently of stored capacity.
- Bursting uses credits, with baseline throughput determined by data stored in
  the Standard storage class.

## Storage Classes

![[Attachments/Cloud/Amazon Elastic File System (EFS)/Exported image 20260724102747-1.png|000 000 000 000 no access 000 for 60 days EFS Stan...]]

**Standard:** frequently accessed files with the lowest latency.
**Infrequent Access (IA):** lower storage cost with per-access charges for files
accessed only a few times each quarter.
**Archive:** Regional, Elastic-throughput storage for files accessed only a few
times per year or less; it has access charges and a 90-day minimum duration.

**Availability and Durability**

- Regional file systems use Standard, IA, and Archive classes across multiple
  Availability Zones.
- One Zone file systems use One Zone and One Zone-IA classes within a single
  Availability Zone. They are not resilient to loss of that Availability Zone,
  so use backups where the data cannot be recreated.

### Lifecycle Management

Lifecycle policies can transition files into IA and Archive based on last
access, and optionally transition them back to Standard on access.

- Lifecycle transitions do not delete files.
- Available transition intervals depend on the destination class; current
  defaults are 30 days without access for IA and 90 days for Archive.

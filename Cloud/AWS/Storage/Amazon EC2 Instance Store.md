---
type: concept
domain: cloud
status: reviewed
aliases:
  - EC2 Instance Store
  - Instance Store
sources:
  - https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-store-lifetime.html
---

# Amazon EC2 Instance Store

Instance store provides temporary block storage on disks physically attached
to the host computer. Availability, size, and device type depend on the EC2
instance type.

- Data survives an instance reboot, but is erased when the instance is stopped,
  hibernated, or terminated.
- Data can also be lost because of an underlying disk failure or some recovery
  and retirement events.
- Appropriate uses include buffers, caches, scratch data, and other temporary
  content that can be recreated.
- Replicate valuable data or copy it to persistent storage such as EBS, EFS, or
  S3 before the instance lifecycle ends.

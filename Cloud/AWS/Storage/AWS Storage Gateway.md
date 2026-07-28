---
type: concept
domain: cloud
status: reviewed
aliases:
  - Storage Gateway
sources:
  - https://docs.aws.amazon.com/storagegateway/latest/tgw/WhatIsStorageGateway.html
  - https://docs.aws.amazon.com/storagegateway/latest/tgw/StorageGatewayConcepts.html
---

# AWS Storage Gateway

AWS Storage Gateway connects on-premises applications to AWS storage through a
virtual machine, hardware appliance, or EC2-hosted gateway. Depending on the
gateway type, it presents file, volume, or virtual tape interfaces and keeps
local cache or primary data on premises.

![[Attachments/Cloud/AWS Storage Gateway/Exported image 20260724102537-0.png|OnPremises aws AWS Cloud NFSSMB 4 Usergroup file s...]]

## S3 File Gateway

Configured S3 buckets are accessible using the NFS and SMB protocol

- Recently used data is cached locally by the gateway.

![[Attachments/Cloud/AWS Storage Gateway/Exported image 20260724102539-1.png|Corporate AWS Cloud aws Data Center HTTPS S3 Stand...]]

## Volume Gateway

Volume Gateway presents iSCSI block volumes and stores cloud-backed data in
AWS.

- Point-in-time backups are stored as Amazon EBS snapshots and can be restored
  as gateway or EBS volumes.
- Cached volumes keep the primary data in AWS and cache recently accessed data
  locally.
- Stored volumes keep the primary data on premises and asynchronously back it
  up to AWS as EBS snapshots.

![[Attachments/Cloud/AWS Storage Gateway/Exported image 20260724102540-2.png|Corporate aws AWS Cloud Data Center Region iSCSI H...]]

## Tape Gateway

Tape Gateway provides a cloud-backed virtual tape library (VTL) to existing
tape backup applications.

- The media changer and virtual tape drives are exposed as iSCSI devices.
- Virtual tapes can be archived to S3 Glacier Flexible Retrieval or S3 Glacier
  Deep Archive, removing the need to operate physical tape infrastructure.

![[Attachments/Cloud/AWS Storage Gateway/Exported image 20260724102546-3.png|Corporate aws AWS Cloud Data Center Region Media i...]]

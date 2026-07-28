---
type: concept
domain: cloud
status: reviewed
sources:
  - https://docs.aws.amazon.com/aws-backup/latest/devguide/whatisbackup.html
  - https://docs.aws.amazon.com/aws-backup/latest/devguide/backup-feature-availability.html
  - https://docs.aws.amazon.com/aws-backup/latest/devguide/vault-lock.html
  - https://docs.aws.amazon.com/aws-backup/latest/devguide/logicallyairgappedvault.html
---

# AWS Backup

AWS Backup is a managed service for centralizing and automating data protection
across supported AWS services and on-premises workloads.

- Resource assignments can select explicit resources, resource types, or
  matching tags. Tag-based assignments automatically include resources that
  meet the configured conditions.
- Backup plans can schedule backups and copies across Regions or accounts.
- Cross-account copies can improve isolation only when the destination account,
  vault access, encryption keys, AWS Organizations configuration, and
  permissions are designed accordingly.
- Continuous backup, cross-Region or cross-account copy, cold storage, and
  restore features vary by resource type and Region.

![[Attachments/Cloud/AWS Backup/Exported image 20260724102401-0.png|Assign AWS Resources K 7 EC2 EBS S3 N Create Backu...]]

## Backup Plan

A backup plan can define:

- backup frequency and backup window
- target backup vault
- retention period
- supported warm-to-cold lifecycle transitions
- cross-Region or cross-account copy actions

## PITR (Point-In-Time Recovery)

Continuous backup can provide point-in-time recovery for supported resource
types. Availability, restore window, and restore granularity depend on the
service and Region; consult the feature-availability matrix rather than
assuming every AWS Backup resource supports PITR.

## AWS Backup Vault

A backup vault is a logical container for recovery points and its access
policy, encryption configuration, notifications, and optional lock.

![[Attachments/Cloud/AWS Backup/Exported image 20260724102403-1.png|C backup Backup Vault Lock Policy Backups cant be ...]]

### AWS Backup Vault Lock

Vault Lock enforces write-once, read-many (WORM) retention:

- **Governance mode:** sufficiently privileged users can remove the lock.
- **Compliance mode:** after its grace period, no customer, account owner, or
  AWS can alter or remove the lock while protected recovery points remain.

Because immutable retention can create unrecoverable configuration mistakes
and ongoing storage charges, test retention settings before the compliance
grace period expires.

### Logically Air-Gapped Vault

A logically air-gapped vault adds isolation by storing backups in an AWS
Backup service-owned account and is always protected by Vault Lock in
compliance mode. Supported resources and Regions vary. It can be shared for
restore through supported AWS RAM or multi-party approval workflows.

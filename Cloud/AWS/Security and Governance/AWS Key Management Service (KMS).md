---
type: concept
domain: cloud
status: imported
aliases:
  - KMS
  - Key Management Service
---

# AWS Key Management Service (KMS)

Managed Service to create, store and control encryption keys

- Integrated with most AWS services (S3, EBS, RDS, Lambda, Secrets Manager, etc)
- All API calls logged to CloudTrail (Auditability)
 
## KMS Key Types

**Symmetric Key:** Single key for encrypt/decrypt used by most AWS services  
**Asymmetric Key:** Public key for encrypt/sign, private key never leaves KMS
 
### AWS Owned

Used by services by default - Cannot Audit

- AWS Created/Configured
- Not visible in account
 
### AWS Managed

Named like aws/s3; aws/ebs - Free

- Created by AWS on first use
- View but can't manage
- Automatic key rotation every 1 year
 
### Customer Managed

Full Control - Key policy, IAM, enable/disable, schedule deletion

- Created explicitly
- 1dollar/month per key
- Automatic / On-demand rotation
 
## Key Policy

Resource-based policy that must be attached to every key

- No access with key policy
- Default key policy gives root account full access
- Custom Key policy define users, roles, that can access the KMS key
    - Define who can administer the key / for cross-account access
 
## Envelope Encryption

Use Temporal Data key to encrypt large data because KMS encrypt/decrypt APIs have 4KB payload limit / Encrypts Temporal data key with KMS key

- Ask KMS to GenerateDataKey: Hands back plaintext data key and encrypted copy
- Use plaintext key to encrypt actual data
- Store encrypted data key next to encrypted data
- Decrypt: Send encrypted data key to KMS, decrypts \> Decrypt large payload
 
## Multi-Region Key

![[Attachments/Cloud/AWS Key Management Service (KMS)/Exported image 20260724102614-0.png|AWS KMS uswest2 multiRegion Replica key arnawskmsu...]]

Identical KMS keys in different AWS regions that can be used interchangeably

- Has same key ID, key material, automatic rotation
- Encrypt in one region, decrypt in other region
- Managed independently
- Primary + Replicas
 
## KMS Services

### S3

SSE-KMS for extra control and full audit trails

- Incur API costs
- User needs KMS:GenerateDataKey to upload, kms:Decrypt to download
 
### EBS

To Launch EC2 instance with encrypted volume, instance's IAM role needs kms:Decrypt access to the key

- Snapshots and AMIs shared between accounts require the key to be shared

![[Attachments/Cloud/AWS Key Management Service (KMS)/Exported image 20260724102616-1.png|aws Account A KMS AMI Key share share aws Account ...]]  

### RDS

Copy an encrypted RDS snapshot to another region

- Specify KMS key in that target region
- Cross-account sharing of encrypted snapshots require sharing KMS key
 
### DynamoDB

Encryption at rest is always on by default (Using AWS-owned key)

- Optionally switch to customer managed key for more control
- Global client-side encryption, encryption on Global DynamoDB

![[Attachments/Cloud/AWS Key Management Service (KMS)/Exported image 20260724102617-2.png|M useast1 KMS 1. Encrypt attribute with primary MR...]]
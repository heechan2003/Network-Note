---
type: concept
domain: cloud
status: imported
aliases:
  - KMS
  - Key Management Service
sources:
  - https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html
  - https://docs.aws.amazon.com/kms/latest/developerguide/rotate-keys.html
  - https://docs.aws.amazon.com/kms/latest/developerguide/key-policy-default.html
  - https://docs.aws.amazon.com/kms/latest/developerguide/mrk-how-it-works.html
  - https://docs.aws.amazon.com/kms/latest/developerguide/services-ebs.html
---

# AWS Key Management Service (KMS)

AWS KMS creates and controls KMS keys and performs cryptographic operations
through managed APIs and HSM-backed infrastructure.

- Many AWS services integrate with KMS, but supported key types and operations
  vary by service.
- CloudTrail can record KMS management and cryptographic API activity for keys
  visible to the account. AWS-owned key activity is not visible to customers.

## KMS Key Types

**Symmetric encryption key:** one secret key for encryption and decryption;
used by most AWS service integrations.
**Asymmetric key:** public/private key pair for supported encryption or signing
algorithms; the private key does not leave KMS unencrypted.
KMS also supports HMAC keys for generating and verifying message authentication
codes.

### AWS Owned

Owned and managed in an AWS service account.

- Not visible or manageable in the customer account, and customer-visible KMS
  key usage auditing is unavailable.
- Rotation behavior is controlled by the owning service.

### AWS Managed

Created in the customer account for a particular service, with aliases such as
`aws/s3` or `aws/ebs`.

- Customers can view the key and audit supported use but cannot change its
  policy, lifecycle, or annual rotation.
- There is no monthly key charge, although API usage charges can apply.

### Customer Managed

Customer controls policies, grants, aliases, enablement, supported rotation,
and scheduled deletion.

- Created explicitly
- Monthly and per-request charges apply; consult current pricing.
- Optional automatic and on-demand rotation applies only to supported key
  material and key types. The default automatic period is 365 days and can be
  configured within current KMS limits.

## Key Policy

Every KMS key has a resource-based key policy.

- IAM permissions are effective only when the key policy or another supported
  authorization mechanism enables them.
- The programmatic default policy grants the account principal permission to
  delegate access through IAM; console-created defaults can also add explicit
  key administrators and users.
- Separate administration permissions from cryptographic-use permissions.
- Cross-account use requires permission in both the key-owning account and the
  caller's account.

## Envelope Encryption

Envelope encryption uses a data key for application data and protects that data
key with a KMS key. It is the standard pattern for data larger than KMS direct
API payload limits.

- `GenerateDataKey` can return a plaintext data key and an encrypted copy.
- Use the plaintext key locally, then erase it from memory as soon as possible.
- Store the encrypted data key with the ciphertext.
- To decrypt, ask KMS to decrypt the data key, then decrypt the application data
  locally.

## Multi-Region Key

![[Attachments/Cloud/AWS Key Management Service (KMS)/Exported image 20260724102614-0.png|AWS KMS uswest2 multiRegion Replica key arnawskmsu...]]

Related primary and replica keys in different Regions share key material and
key ID, allowing interoperable cryptographic operations.

- Each is a separate Regional resource with its own ARN, key policy, aliases,
  grants, and enabled state.
- Rotation is configured on the primary for supported keys and synchronized
  with replicas.
- Multi-Region keys simplify selected cross-Region designs but expand the
  authorization surface; use single-Region keys when cross-Region cryptographic
  interoperability is unnecessary.

## KMS Services

### S3

SSE-KMS for extra control and full audit trails

- Incur API costs
- User needs KMS:GenerateDataKey to upload, kms:Decrypt to download

### EBS

The principal creating or attaching an encrypted EBS volume and the EC2/EBS
service path must be authorized to use the KMS key, commonly through KMS grants.
The guest instance profile does not inherently need `kms:Decrypt` merely to
read and write its attached encrypted volume.

- Snapshots and AMIs shared between accounts require the key to be shared

![[Attachments/Cloud/AWS Key Management Service (KMS)/Exported image 20260724102616-1.png|aws Account A KMS AMI Key share share aws Account ...]]

### RDS

Copy an encrypted RDS snapshot to another region

- Specify KMS key in that target region
- Cross-account sharing of encrypted snapshots require sharing KMS key

### DynamoDB

Encryption at rest is always enabled. The default key is AWS owned; supported
alternatives include an AWS managed key or customer managed key.

- Optionally switch to customer managed key for more control
- Client-side field encryption is a separate application concern and is not
  automatically provided by DynamoDB global tables.

![[Attachments/Cloud/AWS Key Management Service (KMS)/Exported image 20260724102617-2.png|M useast1 KMS 1. Encrypt attribute with primary MR...]]

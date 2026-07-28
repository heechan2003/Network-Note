---
type: concept
domain: cloud
status: imported
aliases:
  - Secrets Manager
sources:
  - https://docs.aws.amazon.com/secretsmanager/latest/userguide/intro.html
  - https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotating-secrets.html
  - https://docs.aws.amazon.com/secretsmanager/latest/userguide/replicate-secrets.html
---

# AWS Secrets Manager

AWS Secrets Manager stores, retrieves, versions, encrypts, and optionally
rotates application secrets.

- Examples include database credentials, API keys, and OAuth tokens.
- Secrets are encrypted with KMS. IAM and resource policies control access.
- Rotation is optional and must update both the secret and the target system.

## Automatic Rotation

Rotation can run on a schedule as often as every four hours. Whether rotation
is disruption-free depends on the target, rotation strategy, connection
handling, and application behavior.

- Some service-managed secrets support managed rotation.
- Secrets Manager provides Lambda rotation templates for supported RDS and
  Aurora engines, DocumentDB, Redshift, and other services.

For other targets, implement and secure a custom Lambda rotation function.
Monitor rotation failures and never log secret values.

## Cross Region Replication

Replicate a primary secret to selected Regions for multi-Region applications or
disaster recovery.

- Rotation occurs on the primary and new values propagate to replicas.
- Replicas contain the same secret value; they do not automatically rewrite
  endpoints for Regional databases or services.
- A replica can be promoted to a standalone secret, after which it no longer
  receives updates from the former primary.

![[Attachments/Cloud/AWS Secrets Manager/Exported image 20260724102620-0.png|M M useast1 Primary uswest2 Secondary Secrets repl...]]

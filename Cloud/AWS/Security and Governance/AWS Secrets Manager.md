---
type: concept
domain: cloud
status: imported
aliases:
  - Secrets Manager
---

# AWS Secrets Manager

Securely store and manage secrets needed by apps

- Database passwords, API keys, OAuth tokens...
- Force rotation of secrets every X days
- Automate generation of secrets on rotation
 
## Automatic Rotation

Automatically roates secrets on schedule without disrupting application

- Built-in rotation: Natively supports rotation on databases (RDS, DocumentDB, Redshift

Custom Rotation: For other services use Lambda to define custom rotation logic
 
## Cross Region Replication

Set up multi-region applications or disaster recovery (DR) strategies by automatically replicating secrets across multiple AWS regions

- Specify target regions

![[Attachments/Cloud/AWS Secrets Manager/Exported image 20260724102620-0.png|M M useast1 Primary uswest2 Secondary Secrets repl...]]
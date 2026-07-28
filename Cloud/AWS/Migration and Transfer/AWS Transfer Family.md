---
type: concept
domain: cloud
status: reviewed
aliases:
  - Transfer Family
sources:
  - https://docs.aws.amazon.com/transfer/latest/userguide/what-is-aws-transfer-family.html
---

# AWS Transfer Family

AWS Transfer Family provides managed file-transfer endpoints and browser-based
transfers into and out of Amazon S3 or Amazon EFS.

- Supported interfaces include SFTP, FTPS, FTP, AS2, and Transfer Family web
  apps. Protocol and storage-backend combinations differ.
- Protocol-enabled servers can preserve existing client workflows while AWS
  manages the endpoint infrastructure.
- Managed workflows can run processing steps such as copying, tagging,
  scanning, filtering, compression, or encryption after uploads.
- Authentication can use service-managed users or supported external identity
  providers, depending on the endpoint configuration.

![[Attachments/Cloud/AWS Transfer Family/Exported image 20260724102550-0.png|MS Active Directory LDAP 8 authenticate TP ... AWS...]]

## Storage Backends

- Amazon S3
- Amazon EFS

Amazon FSx for NetApp ONTAP is not a direct Transfer Family server storage
backend in the current service documentation.

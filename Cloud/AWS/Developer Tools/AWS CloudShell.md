---
type: concept
domain: cloud
status: imported
aliases:
  - CloudShell
---

# AWS CloudShell

Browser-based, pre-authenticated terminal that you can launch directly from the AWS Management Console

- Designed for quick, interactive, ad-hoc administrative tasks
 
## Authentication

Pre-authenticated: CloudShell inherits security credentials of IAM user or role  
Permissions: Access controlled via IAM (cloudshell:* policy)
 
## Storage

1 GB persistent storage per AWS region

- Tied to $HOME directory/repository
- Any file saved outside of $HOME directory are wiped out as session ends
 
## Region

Regional Service, storage separate from different regions

- target other regions by appending --region

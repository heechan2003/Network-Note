---
type: concept
domain: cloud
status: imported
aliases:
  - IAM Role
  - IAM Roles
---

# AWS IAM Roles

IAM entity that defines a set of permissions for making requests to AWS services, and will be used by an AWS service

![[Attachments/Cloud/AWS IAM Roles/Exported image 20260724102440-0.png|IAM Role EC2 Instance virtual server x Access AWS ...]]  

**Trust Policy (The Guest List)**  
Resource-based policy attached to the role

- If Role can be assigned to the services (S3 bucket, Lambda functions...)
 
**Permission Policy (The Powers)**  
Identity-based policy

- Role can't be assigned (Data streams). Service giving data to data streams must be assigned with role
 
## Permission Boundaries

Advanced feature to use a managed policy to set the maximum permissions an IAM entity can get

- Supported for Users and Roles (Not Groups)
- Used to delegate responsibilities to non admins within their permission boundaries
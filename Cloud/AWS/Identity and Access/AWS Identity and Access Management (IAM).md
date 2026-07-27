---
type: concept
domain: cloud
status: imported
aliases:
  - IAM
  - Identity and Access Management
---

# AWS Identity and Access Management (IAM)

Global Service used for Identity and access management

- Root Account created by default (not for use or sharing)
 
## Tags

key-value pairs that can be added to AWS resources
 
## User

People within organization

- Root User or IAM User (User created by Root user)
- can be grouped
- can belong to multiple groups
 
Account Alias: unique alias name assigned to acount  
AWS Multi-session: Login to different users under same browser
 
## Group

Contains users

- doesn't contain other groups
 
## Best Practices

- Dont use root account except for AWS account setup
- One physical user = One AWS user
- Assign users to groups and assign permissions to groups
- Create strong password policy
- Use and enforce MFA￼Create and use roles for giving permissions to AWS services
- Use Access Keys for Programmatic Access to AWS APIs (CLI/SDK)
- Audit permissions of your account using IAM credential report & IAM Access Advisor
- Never share IAM user & Access Keys
 
## AWS SDK

AWS Software Development Kit to access and manage AWS services programmatically

- Language-specific APIs
- Embedded within application
- SDK, Mobile SDK, IoT Devices SDKs
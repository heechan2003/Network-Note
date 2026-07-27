---
type: concept
domain: cloud
status: imported
aliases:
  - Identity Center
  - IAM Identity Center
---

# AWS IAM Identity Center

One login (single sign-on) for all

- AWS accounts in AWS orgnizations
- Business cloud applications
- SAML2.0-enabled applications
- EC2 Window Instances

![[Attachments/Cloud/AWS IAM Identity Center/Exported image 20260724102444-0.png|aws AWS Cloud AWS IAM Identity Center AWS login SS...]]  

## Identity Providers

Built in IAM identity Center  
3rd party AD, One Login, Okta
 
## Permissions

![[Attachments/Cloud/AWS IAM Identity Center/Exported image 20260724102445-1.png|AWS Organization Dev Prod Account Account RDS Auro...]]

### Multi-Account Permissions

Manage access across AWS accounts in your AWS organizations

- Permission Sets: Collection of one ore more IAM policies
- Assigned to user and groups to define AWS access
 
### Application Assignments

SSO Access to many SAML 2.0 business applications

- provide required URLs, Certificates, and metadata
 
### Attribute-Based Access Control (ABAC)

Fine-grained permissions based on users' attributes stored in IAM identity Center Identity Store
 
## AWS Directory Services

### Microsoft AD

Window Server with AD Domain Service

- Centralized security management, create account, assign permissions
- Organized in trees
 
**AWS Managed**  
Create own AD in AWS, manage users locally, supports MFA

- Establish trust connections with on-premises AD
 
### AD Connector

Directory Gateway (proxy) to redirect to on-premises AD, supports MFA

- Managed on-premises AD
 
### Simple AD

AD-compatible managed directory on AWS

- Can't be joined with on-premises AD
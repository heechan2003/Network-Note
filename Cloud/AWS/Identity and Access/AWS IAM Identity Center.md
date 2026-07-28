---
type: concept
domain: cloud
status: imported
aliases:
  - Identity Center
  - IAM Identity Center
sources:
  - https://docs.aws.amazon.com/singlesignon/latest/userguide/getting-started.html
  - https://docs.aws.amazon.com/singlesignon/latest/userguide/permissionsetsconcept.html
  - https://docs.aws.amazon.com/directoryservice/latest/admin-guide/directory_ad_connector.html
---

# AWS IAM Identity Center

AWS IAM Identity Center centrally manages workforce access to assigned AWS
accounts and applications.

- An organization instance supports multi-account access across AWS
  Organizations and organization-wide application assignments.
- An account instance supports application assignments within one account but
  not AWS account access.
- Users access assigned AWS accounts and applications through an AWS access
  portal and can obtain temporary CLI or SDK credentials.

![[Attachments/Cloud/AWS IAM Identity Center/Exported image 20260724102444-0.png|aws AWS Cloud AWS IAM Identity Center AWS login SS...]]

## Identity Providers

- Built-in IAM Identity Center directory
- AWS Managed Microsoft AD or a self-managed Active Directory through AD
  Connector
- External identity providers using SAML 2.0 and SCIM, such as Microsoft Entra
  ID, Okta, or OneLogin

## Permissions

![[Attachments/Cloud/AWS IAM Identity Center/Exported image 20260724102445-1.png|AWS Organization Dev Prod Account Account RDS Auro...]]

### Multi-Account Permissions

An organization instance manages access across AWS accounts in an AWS
organization.

- A permission set is a template containing one or more policies and session
  settings.
- Assigning a permission set to a user or group causes Identity Center to
  create and manage a corresponding role in the target account.

### Application Assignments

Identity Center can assign access to AWS managed and customer managed
applications. Customer managed applications can use SAML 2.0 or supported OAuth
2.0 flows.

- Application configuration can require URLs, certificates, client settings,
  and metadata appropriate to the protocol.

### Attribute-Based Access Control (ABAC)

Attributes from the configured identity source can be passed as session tags
and referenced in IAM policies for attribute-based access control.

## AWS Directory Services

### AWS Managed Microsoft AD

Managed Microsoft Active Directory Domain Services in AWS.

- Supports users, groups, Group Policy, and trust relationships with compatible
  on-premises Active Directory domains.

### AD Connector

Directory gateway that redirects authentication and directory lookups to an
existing self-managed Active Directory without caching directory data in AWS.

- It can integrate with an existing RADIUS MFA infrastructure.
- It has a one-to-one relationship with an on-premises domain and does not
  support transitive trusts.

### Simple AD

AD-compatible managed directory on AWS

- It does not support trust relationships with other domains and has fewer
  features than AWS Managed Microsoft AD.

---
type: concept
domain: cloud
status: imported
aliases:
  - IAM Role
  - IAM Roles
sources:
  - https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html
  - https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html
---

# AWS IAM Roles

An IAM role is an identity with permissions but no long-term credentials.
Authorized AWS services, IAM principals, federated users, and workloads can
assume a role and receive temporary credentials.

![[Attachments/Cloud/AWS IAM Roles/Exported image 20260724102440-0.png|IAM Role EC2 Instance virtual server x Access AWS ...]]

**Trust policy**
A resource-based policy attached to the role.

- Defines which principals may assume the role and under what conditions.
- Service principals vary by service; for example, EC2 uses an instance profile
  to deliver a role's credentials to an instance.

**Permissions policies**
Identity-based policies attached to the role.

- Define what the assumed role session can do. The effective session can be
  further restricted by session policies, permissions boundaries, organization
  policies, resource policies, and explicit denies.

## Permission Boundaries

An IAM managed policy that sets the maximum permissions an identity-based
policy can grant to a user or role.

- Supported for users and roles, not groups.
- A boundary does not grant permissions by itself.
- Commonly used when delegating role or user creation to administrators who
  must stay within defined limits.

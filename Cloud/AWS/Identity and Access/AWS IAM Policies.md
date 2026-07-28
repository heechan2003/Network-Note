---
type: concept
domain: cloud
status: imported
aliases:
  - IAM Policy
  - IAM Policies
sources:
  - https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html
  - https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html
---

# AWS IAM Policies

An IAM policy is a JSON document that defines permissions.

- Identity-based policies attach to users, groups, or roles. Resource-based
  policies attach to supported resources such as S3 buckets or KMS keys.
- Grant least privilege and use conditions and resource scoping where the
  service supports them.

## IAM Policies Inheritance

![[Attachments/Cloud/AWS IAM Policies/Exported image 20260724102430-0.png|Audit Team Developers Operations X inline X X X Al...]]

## IAM Policies Structure

![[Attachments/Cloud/AWS IAM Policies/Exported image 20260724102435-1.png|Consists of Version policy language version, alway...]]

`Version`: policy-language version. Use `2012-10-17` for current policies; it is
not a creation date or policy revision.

**Statement (Main Body of Policy)**
`Sid`: optional statement identifier.
`Effect`: `Allow` or `Deny`; requests start implicitly denied.

- An applicable explicit deny overrides an allow. Effective permissions can
  also be limited by permissions boundaries, session policies, service control
  policies, and resource control policies.

`Action`: service API operations, written as `service:action`.

- Wildcards match multiple actions and should be scoped carefully.

`Resource`: resources to which the statement applies.

- Usually identified by ARN; some actions require `"*"`.

`Condition`: context tests that determine when the statement applies.

- aws:RequestedRegion: Geographical governance
- aws:SourceIp: Network restriction
- ec2:instanceType: Cost Control, EC2 instance restriction
- s3:x-amz-server-side-encryption: Security compliance for S3 bucket
- aws:PrincipalOrgId: Organizations shortcut
- aws:PrincipalTag: ABAC (Attribute-based access control)

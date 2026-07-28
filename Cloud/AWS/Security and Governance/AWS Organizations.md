---
type: concept
domain: cloud
status: imported
aliases:
  - Organizations
sources:
  - https://docs.aws.amazon.com/organizations/latest/userguide/orgs_introduction.html
  - https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_authorization_policies.html
  - https://docs.aws.amazon.com/organizations/latest/userguide/orgs_best-practices_mgmt-acct.html
  - https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_tag-policies.html
---

# AWS Organizations

AWS Organizations centrally groups and governs AWS accounts in a hierarchy.

- It is a global service with one management account and optional delegated
  administrators.
- Consolidated billing combines member-account charges under the management
  account.

## Hierarchy

![[Attachments/Cloud/AWS Organizations/Exported image 20260724102424-0.png|Root Organizational Unit OU Management Account 40 ...]]

### Root

Top-level container for the organization. The management account is directly
under the root and cannot be moved into an OU.

### Organizational Units (OUs)

Logical groups of accounts

- Nest OUs within other OUs

### Management Account

Performs organization-wide administration and consolidated billing. AWS
recommends keeping workloads out of this highly privileged account because
SCPs do not restrict it.

### Member Account

The individual AWS accounts belonging to the organization

## Service Control Policies (SCP)

![[Attachments/Cloud/AWS Organizations/Exported image 20260724102426-1.png|FullAWSAccess OU Root Management Account Can do an...]]

Principal-centric guardrails attached to the root, OUs, or accounts.

- SCPs limit the maximum available permissions for principals, including the
  root user, in member accounts.
- SCPs do not grant permissions and do not apply to the management account.
- Resource control policies (RCPs) are a separate resource-centric
  organization guardrail.

## Resource Access Manager (RAM)

AWS Resource Access Manager is a separate service that integrates with
Organizations to share supported resources, such as subnets and transit
gateways, with accounts or OUs.

- Ownership, billing, and supported actions remain resource-specific; sharing
  does not transfer ownership.

## Tag Policies

Tag policies standardize tag keys, values, and capitalization and can report
compliance.

- Enforcement applies only to supported resource types and configured
  operations.
- Basic tag-policy enforcement does not prevent creation of an entirely
  untagged resource. Use additional controls when mandatory tags are required.

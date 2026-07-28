---
type: concept
domain: cloud
status: imported
aliases:
  - IAM
  - Identity and Access Management
sources:
  - https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html
  - https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html
---

# AWS Identity and Access Management (IAM)

AWS Identity and Access Management is a global service for controlling access
to AWS resources within an account.

- Every AWS account has a root user. Protect it, avoid routine use, and use it
  only for tasks that require root credentials.

## Tags

Key-value metadata supported by many AWS resources. Tags can support
organization, automation, cost allocation, and attribute-based access control,
but tag support and authorization behavior vary by service.

## User

Long-term IAM identities within one AWS account.

- The root user is separate from IAM users.
- IAM users can belong to multiple groups.

Account alias: an account-specific sign-in alias, which must be unique across
AWS products.
AWS Management Console multi-session: work with supported identities in
multiple AWS accounts in one browser.

## Group

Contains users

- doesn't contain other groups

## Best Practices

- Require human users to use federation and temporary credentials; AWS
  recommends IAM Identity Center for centralized workforce access.
- Require workloads to use IAM roles and temporary credentials.
- Require MFA, preferably phishing-resistant passkeys or security keys.
- Protect root-user credentials and avoid routine root use.
- Apply least privilege, validate policies, and regularly remove unused
  identities, permissions, and credentials.
- Create long-term access keys only where temporary credentials cannot meet the
  use case, and never share or embed them in code.
- Audit with credential reports, last-accessed data, CloudTrail, and IAM Access
  Analyzer.

## AWS SDK

AWS SDKs provide language-specific clients for AWS APIs.

- SDK credential-provider chains can automatically use temporary credentials
  supplied by roles or IAM Identity Center.
- Applications should not hard-code access keys.

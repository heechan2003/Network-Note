---
type: concept
domain: cloud
status: reviewed
aliases:
  - IAM Security
  - Security Tools
sources:
  - https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_getting-report.html
  - https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_last-accessed.html
  - https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html
---

# AWS IAM Security Tools

## IAM Credential Report

Account-level CSV report listing IAM users and the status and age of
IAM-managed passwords, the first two access keys, MFA devices, and signing
certificates.

- It does not include every service-specific credential or access key beyond
  the first two.
- A new report can be generated at most once every four hours.

## Last Accessed Information

Shows when principals or policies last used AWS services and, where supported,
actions. Use it as evidence when reducing unused permissions, while accounting
for reporting delay and the documented tracking period.

## IAM Access Analyzer

- Identifies supported resources that permit public or cross-account access.
- Validates policies and can generate policy templates from CloudTrail access
  activity.
- Findings still require review against intended access; the tool does not
  automatically prove that access is safe.

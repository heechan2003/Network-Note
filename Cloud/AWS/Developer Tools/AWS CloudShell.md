---
type: concept
domain: cloud
status: imported
aliases:
  - CloudShell
sources:
  - https://docs.aws.amazon.com/cloudshell/latest/userguide/working-with-aws-cloudshell.html
  - https://docs.aws.amazon.com/cloudshell/latest/userguide/limits.html
  - https://docs.aws.amazon.com/cloudshell/latest/userguide/security_iam_service-with-iam.html
---

# AWS CloudShell

AWS CloudShell is a browser-based shell launched from the AWS Management
Console with AWS CLI and common development and administration tools
preinstalled.

- It is intended for interactive work. Inactive sessions end after roughly
  20–30 minutes and even active sessions end after approximately 12 hours, so
  use another compute service for long-running jobs.

## Authentication

CloudShell obtains temporary, regularly rotated credentials for the console
principal. AWS API calls are limited by that user's or role's IAM permissions.

- IAM also controls who may create and use CloudShell environments.
- Grant only the required CloudShell actions; `cloudshell:*` is broad
  administrative access, not a general least-privilege recommendation.
- Switching roles starts a different CloudShell environment.

## Storage

Public CloudShell environments provide 1 GB of persistent storage in `$HOME`
per user per supported AWS Region.

- Files outside `$HOME` are temporary and recycled after the session.
- If CloudShell is not opened in a Region for 120 days, that Region's
  persistent home-directory data is automatically deleted.
- CloudShell VPC environments do not provide persistent storage; their
  `$HOME` directory is deleted when the environment times out, is restarted,
  or is deleted.

## Region

The selected Region determines the CloudShell compute environment and its
regional persistent storage.

- An AWS CLI command can target another Region with `--region` without moving
  the shell or its files to that Region.

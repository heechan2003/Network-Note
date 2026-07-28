---
type: concept
domain: cloud
status: imported
aliases:
  - IAM Authentication
sources:
  - https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa.html
  - https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_access-keys.html
  - https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp.html
---

# AWS IAM Authentication

## Password Policy

The account password policy sets password requirements for IAM users who sign
in to the AWS Management Console.

- One policy applies across the account.
- It does not apply to the AWS account root user or to identities managed in
  IAM Identity Center or an external identity provider.
- It can specify complexity, reuse, expiration, and recovery behavior.

## MFA (Multi Factor Authentication)

MFA requires an additional authenticator when a user signs in or requests an
MFA-protected operation. AWS recommends phishing-resistant passkeys or security
keys where possible.

### MFA Device

Passkeys and security keys

- FIDO-based device-bound security keys and synced passkeys
- A single security key can hold credentials for multiple root and IAM users

Virtual authenticator applications

- TOTP applications such as Google Authenticator and compatible password
  managers

Hardware TOTP tokens

- AWS-compatible tokens have device seeds registered with AWS.

Root and IAM users can currently register up to eight MFA devices. Root-user
MFA is enforced for all AWS account types.

## Access Keys

Access keys are long-term credentials for signing programmatic AWS API requests.

- An IAM user can manage access keys only when authorized to do so.
- Prefer temporary credentials from roles or IAM Identity Center. Create
  long-term access keys only for use cases that cannot use temporary
  credentials, and never embed them in source code.

## STS (Security Token Service)

AWS Security Token Service issues temporary security credentials.

- Credentials contain an access key ID, secret access key, session token, and
  expiration.
- Federation, role assumption, and workload identity flows use STS.

### STS AssumeRole

`AssumeRole` returns temporary credentials after both the caller's permissions
and the role's trust policy authorize the request.

- Common uses include cross-account access, privilege separation, and workload
  access.

Account A
↓
AssumeRole
↓
Account B

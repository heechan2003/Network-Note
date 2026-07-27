---
type: concept
domain: cloud
status: imported
aliases:
  - IAM Authentication
---

# AWS IAM Authentication

## Password Policy

Enforces Authentication rules for human user logging to AWS console

- Gloabl / Account Wide (One active password policy for every IAM user)
- Contains Password complexity rules
 
## MFA (Multi Factor Authentication)

Protects Users with Password you KNOW + Security device you OWN
 
### MFA Device

Virtual MFA Device

- Google Authenticator
- Authy
 
Universal 2nd Factor (U2F) Security Key

- Physical YubiKey (3rd party, not aws)
- Supports multiple root and IAM users using single security key
 
Hardware Key Fob MFA Device

- provied by Gemalto
- AWS GovCloud(US) MFA provided by SurePassID
 
## Access Keys

Used to access AWS CLI and AWS SDK

- Generated through AWS console
- Users manage their own access keys
- Needed to make access calls to aws resources
 
## STS (Security Token Service)

Temporary AWS Credentials

- AccessKey, SecretKey, Session Token valid for minutes/hours
- SSO (Single Sign On): Login Once access many systems
 
### STS AssumeRole

Temporary credentials

- Cross Account Access / IAM Role + STS AssumeRole
 
Account A  
↓  
AssumeRole  
↓  
Account B
# Organizations

AWS orgnizations allow to group accounts into tree-like structure

- Global Service
- Main Account: Management Account
- Consolidated billing across all accounts: Single payment method
 
## Hierarchy

![Root Organizational Unit OU Management Account 40 ...](Exported%20image%2020260724102424-0.png)

### Root

### Top-level container
 
### Organizational Units (OUs)

Logical groups of accounts

- Nest OUs within other OUs
 
### Management Account

The parent account that handles billing and administrative tasks
 
### Member Account

The individual AWS accounts belonging to the organization
 
## Service Control Policies (SCP)

![FullAWSAccess OU Root Management Account Can do an...](Exported%20image%2020260724102426-1.png)

IAM policies applied to OU or Accounts to restrict Users and Roles

- Define maximum available permissions for the IAM users and roles in those accounts
- Does not apply to Management account (Full admin power)
 
## Resource Access Manager (RAM)

Allows AWS resources such as Transit Gateways and subnets to be shared across AWS accounts

- Allows Multiple accounts to use the same resource
 
## Tag Policies

Ensure that all resources across accounts follow specific tagging rules

- Define tag keys and allowed values
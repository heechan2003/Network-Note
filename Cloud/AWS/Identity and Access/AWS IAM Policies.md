---
type: concept
domain: cloud
status: imported
aliases:
  - IAM Policy
  - IAM Policies
---

# AWS IAM Policies

JSON document defining permissions assgined to users and groups

- least privilege principle: don't give more permissions than a user needs
- Identity-based (User, Group, Role) and resource-based (S3 bucket, KMS key, etc...)
 
## IAM Policies Inheritance

![[Attachments/Cloud/AWS IAM Policies/Exported image 20260724102430-0.png|Audit Team Developers Operations X inline X X X Al...]]  

## IAM Policies Structure

![[Attachments/Cloud/AWS IAM Policies/Exported image 20260724102435-1.png|Consists of Version policy language version, alway...]]

Version: All modern policies = 2012-10-17
 
**Statement (Main Body of Policy)**  
Sid (Statement ID): Optional human readable label given to statements  
Effect: Either Allow/Deny, implicitly denied

- Explicit deny always overwrites any allow

Action: Specific API calls or operations targeted (service:action)

- * means everything (e.g. ec2:*, every action related to ec2)

Resource: Exact AWS resources the action apply to

- Identified by ARN (Amazon Resource Name)

Condition: Busniess logic determining when the policy is active

- aws:RequestedRegion: Geographical governance
- aws:SourceIp: Network restriction
- ec2:instanceType: Cost Control, EC2 instance restriction
- s3:x-amz-server-side-encryption: Security compliance for S3 bucket
- aws:PrincipalOrgId: Organizations shortcut
- aws:PrincipalTag: ABAC (Attribute-based access control)
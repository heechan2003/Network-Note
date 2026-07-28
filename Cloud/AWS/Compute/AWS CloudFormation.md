---
type: concept
domain: cloud
status: imported
aliases:
  - CloudFormation
---

# AWS CloudFormation

Provisions and updates supported AWS and third-party resources from declarative
templates and stack operations. Not every resource behavior is fully managed by
CloudFormation, and stack deletion policies can intentionally retain data.

- Supports Repeatable Deployments
- Used heavily in DR automation
- IaC

## CloudFormation - Service Role

An IAM role that CloudFormation assumes to perform stack operations.

- A user with permission to operate the stack can indirectly cause actions
  allowed by the service role even without direct permissions on each resource
- Restrict stack operations and `iam:PassRole`, and apply least privilege to the
  service role
 ![[Attachments/Cloud/AWS CloudFormation/Exported image 20260724102019-0.png|x Permissions cloudformation User iamPassRole Temp...]]

## CDK (Cloud Development Kit)

Infrastructure as Code framework that defines AWS resources using programming languages.

- Higher-level tool that uses CloudFormation underneath

CDK
↓
Generates CloudFormation
↓
CloudFormation creates resources

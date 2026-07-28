---
type: concept
domain: cloud
status: imported
aliases:
  - Systems Manager
  - SSM
sources:
  - https://docs.aws.amazon.com/systems-manager/latest/userguide/what-is-systems-manager.html
  - https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager.html
  - https://docs.aws.amazon.com/systems-manager/latest/userguide/what-is-a-parameter.html
  - https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-policies.html
---

# AWS Systems Manager

AWS Systems Manager provides operations, automation, inventory, patching, and
remote-access capabilities for supported AWS, hybrid, and multicloud nodes.

- Managed nodes generally require SSM Agent or a supported agentless feature,
  IAM authorization, and outbound connectivity to the required endpoints.

![[Attachments/Cloud/AWS Systems Manager/Exported image 20260724102457-0.png|Amazon SNS notification EventBridge trigger Amazon...]]

## Run Command

Runs an SSM Command document on one or more managed nodes without interactive
login.

- Control targets, concurrency, error thresholds, output, and notifications.
- Commands run with powerful node-local privileges by default, so restrict both
  who can invoke documents and which documents and targets they can use.

## Patch Manager

Automates scanning and installation of supported operating-system updates on
managed nodes.

- Patch support and classifications depend on the operating system.
- Maintenance windows and Quick Setup patch policies can coordinate schedules,
  but application patching is not universal.

![[Attachments/Cloud/AWS Systems Manager/Exported image 20260724102459-1.png|AWS Console AWS SDK Maintenance Windows run AWSRun...]]

## Maintenance Windows

Defines a schedule for when to perform actions on instances

- OS patching, updating drivers, installing software

## Automation

Simplifies common maintenance and deployment tasks of EC2 instances and other AWS resources

- Runbooks: SSM document to define actions performed on EC2 instances or AWS resources

![[Attachments/Cloud/AWS Systems Manager/Exported image 20260724102503-2.png|AWS Console AWS SDK Maintenance Amazon AWS Config ...]]

## Session Manager

Provides IAM-controlled interactive shell and port-forwarding sessions to EC2
and supported hybrid or multicloud managed nodes.

- It does not require inbound SSH/RDP ports, a public IP, bastion hosts, or SSH
  keys.
- Configure session logging deliberately. SSH and port-forwarding session
  content cannot be logged by Session Manager in the same way as standard
  shell sessions.

## Parameter Store

Hierarchical key-value storage for configuration and lightweight secrets.

- `String`, `StringList`, and KMS-encrypted `SecureString` parameter types are
  supported; only the value of a `SecureString` is encrypted.
- Use IAM and KMS policies to control access. Do not put sensitive data in
  parameter names or descriptions.
- For credentials requiring managed rotation, cross-account access, or
  fine-grained secret auditing, AWS recommends Secrets Manager.

![[Attachments/Cloud/AWS Systems Manager/Exported image 20260724102505-3.png|Applications Plaintext Encrypted configuration con...]]

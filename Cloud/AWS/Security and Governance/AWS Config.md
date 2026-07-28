---
type: concept
domain: cloud
status: reviewed
aliases:
  - Config
sources:
  - https://docs.aws.amazon.com/config/latest/developerguide/select-resources.html
  - https://docs.aws.amazon.com/config/latest/developerguide/evaluate-config_components.html
  - https://docs.aws.amazon.com/config/latest/developerguide/remediation.html
---

# AWS Config

AWS Config records configuration state for supported resources and evaluates
that state against rules.

- Configuration recording is Regional, with special handling for global
  resource types.
- Scope, resource support, recording frequency, and rule triggers determine
  what is captured and when.

## Operation

Continuous recording writes a configuration item when a supported recorded
resource changes; daily recording writes the most recent changed state for the
day. History is not a packet-level or application-level audit trail.

- Resource Dependency Mapping: Maps out relationship
    - For example, a security-group configuration item can include relationships
      to associated supported resources.

## Config Rules

Managed or custom rules evaluate recorded resource configuration.

- Rules can be change-triggered, periodic, or hybrid. Some rules also support
  proactive evaluation before deployment, but proactive Config evaluation does
  not itself block deployment.

### Compliance States

For a suitable enabled rule and recorder scope, an unencrypted EBS volume can
be marked `NON_COMPLIANT` after the resource is recorded and evaluated. Config
processing is asynchronous, so “instant” detection is not guaranteed.

![[Attachments/Cloud/AWS Config/Exported image 20260724102525-0.png|Use EventBridge to trigger notifications when AWS ...]]

### Automated Remediation

Config can use Systems Manager Automation runbooks for remediation.

- Automatic remediation can change resources and should be tested with retry,
  exception, blast-radius, and rollback behavior in mind.

![[Attachments/Cloud/AWS Config/Exported image 20260724102526-1.png|expired monitor trigger AutoRemediation Action SSM...]]

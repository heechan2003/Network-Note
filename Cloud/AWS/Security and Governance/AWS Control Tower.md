---
type: concept
domain: cloud
status: reviewed
aliases:
  - Control Tower
sources:
  - https://docs.aws.amazon.com/controltower/latest/userguide/what-is-control-tower.html
  - https://docs.aws.amazon.com/controltower/latest/userguide/how-controls-work.html
---

# AWS Control Tower

AWS Control Tower orchestrates a governed multi-account landing zone using AWS
Organizations and other AWS services.

- Account Factory standardizes account provisioning.
- Controls, logging accounts, and organizational-unit registration help apply
  governance, but they do not make every workload automatically secure or
  compliant.

## Controls

Controls provide preventive, detective, or proactive governance. “Guardrail”
is the former term.

- Preventive controls use service control policies (SCPs) or resource control
  policies (RCPs) to deny prohibited actions.
- Detective controls use AWS Config rules to identify deployed noncompliance.
- Proactive controls use CloudFormation hooks to reject noncompliant resources
  provisioned through CloudFormation.

![[Attachments/Cloud/AWS Control Tower/Exported image 20260724102448-0.png|AWS Control Tower Guardrail trigger notify Detecti...]]

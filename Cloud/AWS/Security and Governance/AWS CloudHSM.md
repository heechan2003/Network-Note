---
type: concept
domain: cloud
status: imported
aliases:
  - CloudHSM
---

# AWS CloudHSM

Managed Hardware Security Module (HSM) Service that lets you generate, store, and use cryptographic keys inside dedicated, single-tenant HSM hardware

- AWS manages infrastructure, user controls the keys

![[Attachments/Cloud/AWS CloudHSM/Exported image 20260724102634-0.png|AWS manages the Hardware SSL Connection User manag...]]  

## High Availability

CloudHSM clusters spread across Multi AZ (HA)

![[Attachments/Cloud/AWS CloudHSM/Exported image 20260724102635-1.png|Availability Zone 1 CloudHSM 1 CloudHSM Client Ava...]]  

## Integration

![[Attachments/Cloud/AWS CloudHSM/Exported image 20260724102636-2.png|CloudHSM Connector Amazon RDS RDS DB Instance KMS ...]]

Integration with AWS KMS

- Configure KMS custom Key Store with CloudHSM
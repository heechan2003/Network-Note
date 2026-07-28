---
type: concept
domain: cloud
status: reviewed
aliases:
  - CloudHSM
sources:
  - https://docs.aws.amazon.com/cloudhsm/latest/userguide/introduction.html
  - https://docs.aws.amazon.com/cloudhsm/latest/userguide/clusters.html
  - https://docs.aws.amazon.com/cloudhsm/latest/userguide/cluster-high-availability-load-balancing.html
---

# AWS CloudHSM

AWS CloudHSM provides dedicated, single-tenant hardware security modules for
generating, storing, and using cryptographic keys.

- AWS manages the HSM appliances and service infrastructure; the customer
  manages HSM users, credentials, keys, applications, availability design, and
  backups.
- Applications use CloudHSM client libraries and supported cryptographic
  interfaces. CloudHSM is lower-level and more operationally involved than
  AWS KMS.

![[Attachments/Cloud/AWS CloudHSM/Exported image 20260724102634-0.png|AWS manages the Hardware SSL Connection User manag...]]

## High Availability

A cluster can contain multiple synchronized HSMs. For high availability, AWS
recommends at least two HSMs placed in different Availability Zones. A
single-HSM cluster remains a single point of failure.

![[Attachments/Cloud/AWS CloudHSM/Exported image 20260724102635-1.png|Availability Zone 1 CloudHSM 1 CloudHSM Client Ava...]]

## Integration

![[Attachments/Cloud/AWS CloudHSM/Exported image 20260724102636-2.png|CloudHSM Connector Amazon RDS RDS DB Instance KMS ...]]

AWS KMS can use a CloudHSM cluster as a custom key store. KMS then provides the
KMS API and integrations while the key material is protected in the customer's
CloudHSM cluster. The custom key store inherits CloudHSM availability and
operational dependencies.

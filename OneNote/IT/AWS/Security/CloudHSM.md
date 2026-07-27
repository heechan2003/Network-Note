# CloudHSM

Managed Hardware Security Module (HSM) Service that lets you generate, store, and use cryptographic keys inside dedicated, single-tenant HSM hardware

- AWS manages infrastructure, user controls the keys

![AWS manages the Hardware SSL Connection User manag...](Exported%20image%2020260724102634-0.png)  

### High Availability

CloudHSM clusters spread across Multi AZ (HA)

![Availability Zone 1 CloudHSM 1 CloudHSM Client Ava...](Exported%20image%2020260724102635-1.png)  

### Integration

![CloudHSM Connector Amazon RDS RDS DB Instance KMS ...](Exported%20image%2020260724102636-2.png)

Integration with AWS KMS

- Configure KMS custom Key Store with CloudHSM
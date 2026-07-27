---
type: concept
domain: cloud
status: imported
aliases:
  - Config
---

# AWS Config

Primary tool for compliance,audit and resource tracking

- Evaluates Compliance and State
- Compliance and Relationships tool
- per-region service
 
## Operation

Continuously takes snapshots of infrastructure, builds timeline showing exactly how a resource's settings changed over time

- Resource Dependency Mapping: Maps out relationship
    - e.g. Security group change, then maps every EC2 instances related to the security group
 
## Config Rules

Set rules (either pre-built managed rules by AWS or custom ones via Lambda) on AWS resources to evaluate live architecture

- Evaluated/triggered for each config change and/or at regular time intervals
 
### Compliance States

If someone launches an unencrypted EBS volume, Config instantly flags that resource as Noncompliant

![[Attachments/Cloud/AWS Config/Exported image 20260724102525-0.png|Use EventBridge to trigger notifications when AWS ...]]  

### Automated Remediation

Config can tie directly into AWS systems Manger (SSM) Automation Documents

- e.g. if engineer creates a public S3 bucket, AWS config can catch it, make it noncompliant, automatically trigger SSM script to change bucket policy back to private

![[Attachments/Cloud/AWS Config/Exported image 20260724102526-1.png|expired monitor trigger AutoRemediation Action SSM...]]
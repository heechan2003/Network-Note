---
type: concept
domain: cloud
status: reviewed
aliases:
  - Security Group
  - Security Groups
sources:
  - https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html
  - https://docs.aws.amazon.com/vpc/latest/userguide/security-group-rules.html
---

# AWS Security Groups

A security group is a stateful virtual firewall associated with supported
network interfaces and resources.

- Examples include EC2 network interfaces, RDS databases, EFS mount targets,
  and supported load balancers.
- Response traffic for an allowed connection is permitted regardless of rules
  in the reverse direction.

## EC2

![[Attachments/Cloud/Security Groups (AWS)/Exported image 20260724102603-0.png|Your Computer IP XX.XX.XX.XX Security Group 1 Port...]]

Controls traffic allowed to and from an EC2 network interface.

- Rules allow traffic; security groups have no deny rules.
- A newly created security group has no inbound rules and normally starts with
  an allow-all outbound rule. If that outbound rule is removed and no outbound
  rules remain, outbound traffic is denied.
- Multiple associated security groups combine their allow rules.
- Rules can use CIDR ranges, prefix lists, or supported security-group
  references.
 ![[Attachments/Cloud/Security Groups (AWS)/Exported image 20260724102605-1.png|Security Port 123 Group 2 EC2 Instance attached IP...]]

A security-group reference selects private network interfaces associated with
the referenced group; it does not copy that group's rules and is not transitive.

## ELB

![[Attachments/Cloud/Security Groups (AWS)/Exported image 20260724102607-2.png|LOAD BALANCER HTTPS HTTP HTTP Restricted From anyw...]] ![[Attachments/Cloud/Security Groups (AWS)/Exported image 20260724102611-3.png|Load Balancer Security Group Type 1 Protocol Port ...]]

## Database

Allow database port from the application security group not from 0.0.0.0/0

### Bad Configuration

DB Security Group

Inbound:
TCP 3306 (MySQL)
Source: 0.0.0.0/0

### Good Configuration

SG-DB

Inbound:
TCP 3306
Source: SG-App

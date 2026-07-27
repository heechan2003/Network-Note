---
type: concept
domain: cloud
status: imported
aliases:
  - Security Group
  - Security Groups
---

# AWS Security Groups

A virtual Firewall attached to

- EC2, RDS, EFS, Load Balancers, ENIs
- Stateful (Inbound allowed - Response traffic automatically allowed)
 
## EC2

![[Attachments/Cloud/Security Groups (AWS)/Exported image 20260724102603-0.png|Your Computer IP XX.XX.XX.XX Security Group 1 Port...]]

Fundamental network security in AWS / Firewall on EC2 instance

- control traffic allowed in or out of EC2 instance
- Only contains allow rules
- Inbound Traffic implicit deny, Outbound Traffic impicit allow
- Access to Ports, Authorised IP Ranges
 ![[Attachments/Cloud/Security Groups (AWS)/Exported image 20260724102605-1.png|Security Port 123 Group 2 EC2 Instance attached IP...]]

Security group reference for access
 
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
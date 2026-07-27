# Security Group

A virtual Firewall attached to

- EC2, RDS, EFS, Load Balancers, ENIs
- Stateful (Inbound allowed - Response traffic automatically allowed)
 
## EC2

![Your Computer IP XX.XX.XX.XX Security Group 1 Port...](Exported%20image%2020260724102603-0.png)

Fundamental network security in AWS / Firewall on EC2 instance

- control traffic allowed in or out of EC2 instance
- Only contains allow rules
- Inbound Traffic implicit deny, Outbound Traffic impicit allow
- Access to Ports, Authorised IP Ranges
 ![Security Port 123 Group 2 EC2 Instance attached IP...](Exported%20image%2020260724102605-1.png)

Security group reference for access
 
## ELB

![LOAD BALANCER HTTPS HTTP HTTP Restricted From anyw...](Exported%20image%2020260724102607-2.png) ![Load Balancer Security Group Type 1 Protocol Port ...](Exported%20image%2020260724102611-3.png)  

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
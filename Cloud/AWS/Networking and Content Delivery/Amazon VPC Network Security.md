---
type: concept
domain: cloud
status: imported
aliases:
  - VPC Security
---

# Amazon VPC Network Security

![[Attachments/Cloud/Amazon VPC Network Security/Exported image 20260724102842-0.png|Incoming Request Outgoing Request Subnet Subnet NA...]]  

## Security Traffic

Internet  
↓  
Internet Gateway  
↓  
Route Table  
↓  
NACL  
↓  
Security Group  
↓  
EC2
 
**Troubleshooting Order**  
Route Table, IGW, NACL, SG, App
 
## Security Group

Virtual Firewall attached to an ENI (Elastic Network Interface)

- Instance-level Firewall
- Stateful: Inbound traffic allowed \> Response also automatically allowed
 
### Allow Rules Only

SG can't explicitly deny traffic

- Can only allow traffic and implicitly deny everything else
- Default: Deny All Inbound, Allow All Outbound
 
### Reference

Instead of IP address, reference another SG

- Web Tier SG: SG-Web
- Database Tier SG: SG-DB
 
## NACL (Network ACLs)

Firewall attached to subnet

- Subnet level firewall
- Stateless: If inbound traffic is allowed, Outbound traffic must also be allowed
- Supports Allow and Deny
- Rule order matters
 
### Default

Inbound, Outbound Allow ALL
 
### Custom

Inbound, Outbound Deny All
 
## Network Firewall

managed Firewall service for VPCs

- DPI
- Stateful filtering
- Domain Filtering
- intrusion prevention
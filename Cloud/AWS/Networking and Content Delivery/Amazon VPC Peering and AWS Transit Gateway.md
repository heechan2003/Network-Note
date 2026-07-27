---
type: concept
domain: cloud
status: imported
aliases:
  - VPC Peering
  - Transit Gateway
  - AWS Transit Gateway
---

# Amazon VPC Peering and AWS Transit Gateway

Privately connect two VPCs using AWS network

- Behave as if they were in the same network
- Must not have overlapping CIDRs
- Not transitive
    - VPC-A -\> VPC-B
    - VPC-B -\> VPC-C
    - A can't talk to C (Not transitive)
- Must update route table in each VPC's subnets

![[Attachments/Cloud/Amazon VPC Peering and AWS Transit Gateway/Exported image 20260724102808-0.png|VPC Peering Region Internet VPC NACL NACL do www P...]]  
![[Attachments/Cloud/Amazon VPC Peering and AWS Transit Gateway/Exported image 20260724102810-1.png|1 VPC A VPC Peering A B VPC Peering A C VPC B VPC ...]]  

## AWS Transit Gateway

A central Networking Hub (Router for VPCs)

- Hub and Spoke model
- One central Hub
- Transitive Routing Supported
- Replaced CloudHub (Feature of AWS VPN that allows multiple sites to communicate through AWS)

![[Attachments/Cloud/Amazon VPC Peering and AWS Transit Gateway/Exported image 20260724102813-2.png|AWS Direct Connect Gateway Amazon VPC Amazon VPC T...]]  

### Transit Gateway + VPN ECMP

ECMP = Equal Cost multi-path routing

- Routing Strategy to allow to forward a packet over multiple best path

![[Attachments/Cloud/Amazon VPC Peering and AWS Transit Gateway/Exported image 20260724102815-3.png|VPC VPC attachment Corporate data center VPC VPC a...]]  

### Transit Gateway + Direct Connect

Direct Connect between multiple accounts

![[Attachments/Cloud/Amazon VPC Peering and AWS Transit Gateway/Exported image 20260724102816-4.png|aws AWS Cloud Corporate M Region data center Accou...]]
---
type: concept
domain: cloud
status: imported
aliases:
  - Hybrid Networking
---

# AWS Hybrid Networking

## Site-to-Site VPN

Site-to-Site VPN securely connects an on-premise network to AWS over the public internet

- Deployed quickly

![[Attachments/Cloud/AWS Hybrid Networking/Exported image 20260724102819-0.png|Route Table Route Propagation enabled VPC Private ...]]  

### Customer Gateway (CGW)

Lives on-premises
 
### Virtual Private Gateway (VGW)

Lives in AWS attached to VPC
 
## Direct Connect (DX)

Provides dedicated private connection from a remote network to VPC

- Dedicated connection must be setup between DC and AWS direct connection locations
- Requires Virtual Private Gateway on VPC
- No congestion, High bandwidth
- Hosted: 50Mbps, 500Mbps, 10Gbps
- Dedicated: 1Gbps, 10Gbps

![[Attachments/Cloud/AWS Hybrid Networking/Exported image 20260724102821-1.png|Region useast1 VPC Corporate data center Private S...]]  

### Direct Connection Gateway

Setup direct Connect to one or more VPC in many different regions

![[Attachments/Cloud/AWS Hybrid Networking/Exported image 20260724102826-2.png|M Region Region useast1 uswest1 VPC VPC Customer n...]]  

## Direct Connect + Site-to-Site VPN

![[Attachments/Cloud/AWS Hybrid Networking/Exported image 20260724102829-3.png|Region useast1 VPC Availability Zone useast1a Corp...]]

- Set up Site-to-Site VPN Back up or another Direct Connect
 
## Bastion Host

EC2 instance used as a secure entry point into private subnets

- Only server exposed to the internet while private instances remain inaccessible directly from outside the VPC
- SSH into private EC2 instances
 ![[Attachments/Cloud/AWS Hybrid Networking/Exported image 20260724102831-4.png|Users SSH VPC Co Public Subnet Security Group Bast...]]
---
type: concept
domain: cloud
status: imported
aliases:
  - VPC Endpoint
  - VPC Endpoints
---

# Amazon VPC Endpoints

VPC Endpoint allows private communications between VPC and AWS services

- Traffic stays on AWS network
- No IGW, NAT gateway, Public IP

![[Attachments/Cloud/Amazon VPC Endpoints/Exported image 20260724102848-0.png|M Region VPC Private Subnet VPC Endpoint EC2 Insta...]] ![[Attachments/Cloud/Amazon VPC Endpoints/Exported image 20260724102850-1.png|Users aws AWS Cloud S2S VPN Direct Connect M Regio...]]  

## Gateway Endpoint

- Works through Route Tables - AWS automatically added routes
    - Dest: S3 Prefix List, Target: Gateway Endpoint
- S3, Dynamo DB
 
## Interface Endpoint

An inteface endpoint creates an Elastic Network Interface (ENI) inside subnet

- ENI becomes private entry point to an AWS service
- Almost everything else
 
### VPC PrivateLink

PrivateLink is the underlying AWS technology behind interface endpoints

- Interface Endpoint implemented using PrivateLink
- Allows private connectivity to services over private IP addresses without exposing traffic to the internet
 
## Endpoint Policy

Extra permission layer for a VPC endpoint

- What can be accessed through this Endpoint
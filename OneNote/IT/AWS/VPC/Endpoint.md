# VPC Endpoint

VPC Endpoint allows private communications between VPC and AWS services

- Traffic stays on AWS network
- No IGW, NAT gateway, Public IP

![M Region VPC Private Subnet VPC Endpoint EC2 Insta...](Exported%20image%2020260724102848-0.png) ![Users aws AWS Cloud S2S VPN Direct Connect M Regio...](Exported%20image%2020260724102850-1.png)  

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
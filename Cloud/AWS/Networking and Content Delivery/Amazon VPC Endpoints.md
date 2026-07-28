---
type: concept
domain: cloud
status: imported
aliases:
  - VPC Endpoint
  - VPC Endpoints
sources:
  - https://docs.aws.amazon.com/vpc/latest/privatelink/what-is-privatelink.html
  - https://docs.aws.amazon.com/vpc/latest/privatelink/gateway-endpoints.html
  - https://docs.aws.amazon.com/vpc/latest/privatelink/concepts.html
  - https://docs.aws.amazon.com/vpc/latest/privatelink/vpce-gateway-load-balancer.html
---

# Amazon VPC Endpoints

A VPC endpoint provides private connectivity from a VPC to a supported service,
resource, appliance service, or VPC Lattice service network.

- Endpoint traffic stays on the AWS network
- The client does not need an internet gateway, NAT gateway, or public IP for
  that path

![[Attachments/Cloud/Amazon VPC Endpoints/Exported image 20260724102848-0.png|M Region VPC Private Subnet VPC Endpoint EC2 Insta...]] ![[Attachments/Cloud/Amazon VPC Endpoints/Exported image 20260724102850-1.png|Users aws AWS Cloud S2S VPN Direct Connect M Regio...]]

## Gateway Endpoint

- Works through selected route tables; AWS adds service-prefix-list routes
    - Dest: S3 Prefix List, Target: Gateway Endpoint
- Supports Amazon S3 and DynamoDB in the endpoint's Region
- Does not use AWS PrivateLink and has no additional endpoint charge

## Interface Endpoint

An interface endpoint creates an endpoint network interface in each selected
subnet.

- The endpoint's private IP addresses and DNS names become entry points to a
  supported AWS, partner, Marketplace, or customer endpoint service
- Security groups control traffic to the endpoint network interfaces
- Availability, protocols, private DNS, endpoint-policy support, hourly
  pricing, and data-processing charges vary by service and configuration

### VPC PrivateLink

AWS PrivateLink powers interface, resource, service-network, and Gateway Load
Balancer endpoints. Gateway endpoints for S3 and DynamoDB are the exception.

- It supports private connectivity to provider services or resources without
  internet exposure or full routed connectivity between VPCs

## Other Endpoint Types

- A Gateway Load Balancer endpoint is a route-table target for inserting a
  fleet of virtual appliances
- A resource endpoint connects privately to a shared resource configuration,
  such as a database, IP address, or domain-name target
- A service-network endpoint connects a VPC to an Amazon VPC Lattice service
  network

## Endpoint Policy

IAM resource policy attached to a supported VPC endpoint.

- It limits which principals can use the endpoint to access specified service
  resources and actions
- It does not replace the identity policy or resource policy used by the target
  service, and the default endpoint policy commonly allows all access

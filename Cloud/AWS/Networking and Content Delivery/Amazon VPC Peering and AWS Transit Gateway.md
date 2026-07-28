---
type: concept
domain: cloud
status: imported
aliases:
  - VPC Peering
  - Transit Gateway
  - AWS Transit Gateway
sources:
  - https://docs.aws.amazon.com/vpc/latest/peering/vpc-peering-basics.html
  - https://docs.aws.amazon.com/vpc/latest/tgw/how-transit-gateways-work.html
  - https://docs.aws.amazon.com/vpn/latest/s2svpn/Examples.html
---

# Amazon VPC Peering and AWS Transit Gateway

VPC peering privately routes traffic directly between two VPCs using the AWS
network.

- Resources can communicate with private addresses when routing and security
  rules permit, but the VPCs remain separate administrative and routing domains
- IPv4 and IPv6 CIDR blocks must not overlap
- Not transitive
    - VPC-A -\> VPC-B
    - VPC-B -\> VPC-C
    - A can't talk to C (Not transitive)
- Each side must add routes for the peer and allow traffic through applicable
  security groups and network ACLs
- Peering does not provide edge-to-edge routing through the peer's internet
  gateway, NAT gateway, VPN, Direct Connect connection, or gateway endpoint

![[Attachments/Cloud/Amazon VPC Peering and AWS Transit Gateway/Exported image 20260724102808-0.png|VPC Peering Region Internet VPC NACL NACL do www P...]]
![[Attachments/Cloud/Amazon VPC Peering and AWS Transit Gateway/Exported image 20260724102810-1.png|1 VPC A VPC Peering A B VPC Peering A C VPC B VPC ...]]

## AWS Transit Gateway

Regional virtual router for VPCs and on-premises networks.

- Hub and Spoke model
- Can centralize routing through one or more transit-gateway route tables
- Transitive Routing Supported
- Supports attachments such as VPCs, VPNs, Direct Connect gateways, peered
  transit gateways, and Transit Gateway Connect
- It is an alternative to many full-mesh or VPN CloudHub designs; VPN CloudHub
  still exists and was not universally “replaced”

![[Attachments/Cloud/Amazon VPC Peering and AWS Transit Gateway/Exported image 20260724102813-2.png|AWS Direct Connect Gateway Amazon VPC Amazon VPC T...]]

### Transit Gateway + VPN ECMP

ECMP means equal-cost multipath routing.

- Transit Gateway can distribute eligible flows across equal-cost paths for
  supported attachment types. VPN ECMP must be enabled and requires compatible
  dynamic routing; it does not split one flow packet-by-packet

![[Attachments/Cloud/Amazon VPC Peering and AWS Transit Gateway/Exported image 20260724102815-3.png|VPC VPC attachment Corporate data center VPC VPC a...]]

### Transit Gateway + Direct Connect

A Direct Connect gateway and transit virtual interface can connect customer
networks to one or more Transit Gateways, including supported cross-account
associations. It is not a direct physical circuit between AWS accounts.

![[Attachments/Cloud/Amazon VPC Peering and AWS Transit Gateway/Exported image 20260724102816-4.png|aws AWS Cloud Corporate M Region data center Accou...]]

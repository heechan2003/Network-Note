---
type: concept
domain: cloud
status: reviewed
aliases:
  - Hybrid Networking
sources:
  - https://docs.aws.amazon.com/vpn/latest/s2svpn/how_it_works.html
  - https://docs.aws.amazon.com/vpn/latest/s2svpn/VPNTunnels.html
  - https://docs.aws.amazon.com/directconnect/latest/UserGuide/connection_options.html
  - https://docs.aws.amazon.com/directconnect/latest/UserGuide/WorkingWithVirtualInterfaces.html
  - https://docs.aws.amazon.com/directconnect/latest/UserGuide/encryption-in-transit.html
  - https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager.html
---

# AWS Hybrid Networking

## Site-to-Site VPN

AWS Site-to-Site VPN creates IPsec tunnels between a customer gateway device and
a supported AWS-side target such as a virtual private gateway or transit
gateway.

- Internet-based VPNs are generally quicker to provision than a physical
  circuit
- Each connection has two tunnels; configure and monitor both for redundancy

![[Attachments/Cloud/AWS Hybrid Networking/Exported image 20260724102819-0.png|Route Table Route Propagation enabled VPC Private ...]]

### Customer Gateway (CGW)

A customer gateway is the AWS resource that represents the physical or virtual
gateway device in the remote network. The device itself lives outside AWS and
must be configured separately.

### Virtual Private Gateway (VGW)

AWS-side VPN concentrator that attaches to a VPC. Transit Gateway and Cloud WAN
are other target options and support additional topologies.

## Direct Connect (DX)

Provides a dedicated network connection from a customer network to a Direct
Connect location. Virtual interfaces then provide access to private VPC
resources, public AWS endpoints, or transit gateways.

- A network provider or colocation cross-connect is required to reach the
  Direct Connect location
- A private virtual interface can use a virtual private gateway or Direct
  Connect gateway; a transit virtual interface uses a Direct Connect gateway
  with Transit Gateway
- Direct Connect can provide more consistent performance, but does not promise
  congestion-free service and a single connection is not resilient
- Hosted connections currently range from 50 Mbps through 25 Gbps, depending
  on the partner
- Dedicated port speeds are 1, 10, 100, and 400 Gbps
- Traffic is not encrypted by Direct Connect by default. Use application-layer
  encryption, IPsec over Direct Connect, or supported MACsec where required

![[Attachments/Cloud/AWS Hybrid Networking/Exported image 20260724102821-1.png|Region useast1 VPC Corporate data center Private S...]]

### Direct Connect Gateway

Associates private or transit virtual interfaces with virtual private gateways,
Transit Gateways, or supported Cloud WAN resources. It can reach multiple VPCs
across accounts and Regions subject to routing, association, and overlapping-
prefix restrictions.

![[Attachments/Cloud/AWS Hybrid Networking/Exported image 20260724102826-2.png|M Region Region useast1 uswest1 VPC VPC Customer n...]]

## Direct Connect + Site-to-Site VPN

![[Attachments/Cloud/AWS Hybrid Networking/Exported image 20260724102829-3.png|Region useast1 VPC Availability Zone useast1a Corp...]]

- Use independently located Direct Connect connections and/or Site-to-Site VPN
  according to the required resiliency model; one VPN alone does not make a
  single Direct Connect location resilient

## Bastion Host

Hardened jump host used as a controlled entry point to private resources.

- If internet-facing, restrict source addresses, authentication, privileges,
  patching, logging, and lateral access
- It can proxy SSH or other administrative connections
- Systems Manager Session Manager is often preferable for managed instances
  because it can avoid inbound ports, public exposure, bastion maintenance, and
  SSH-key distribution
 ![[Attachments/Cloud/AWS Hybrid Networking/Exported image 20260724102831-4.png|Users SSH VPC Co Public Subnet Security Group Bast...]]

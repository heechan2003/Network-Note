---
type: concept
domain: cloud
status: reviewed
aliases:
  - VPC
  - Amazon VPC
  - Virtual Private Cloud
sources:
  - https://docs.aws.amazon.com/vpc/latest/userguide/vpc-subnet-basics.html
  - https://docs.aws.amazon.com/vpc/latest/userguide/subnet-sizing.html
  - https://docs.aws.amazon.com/vpc/latest/userguide/default-vpc.html
---

# Amazon Virtual Private Cloud (VPC)

Logically isolated virtual network in AWS.

- Exists within a single AWS Region
- Can span multiple Availability Zones
- Has one or more IPv4 CIDR blocks and can have IPv6 CIDR blocks
- Contains subnets, route tables, gateways, endpoints, and security controls

![[Attachments/Cloud/Amazon Virtual Private Cloud (VPC)/Exported image 20260724102800-0.png|Amazon DynamoDB Region VPC Flow Logs Internet VPC ...]]

## CIDR Block

Classless Inter-Domain Routing

## AWS-Reserved IPv4 Addresses

AWS reserves the first four and last IPv4 addresses of each subnet CIDR. For
the example subnet `10.0.0.0/24`:

- `10.0.0.0`: Network address
- `10.0.0.1`: VPC router
- `10.0.0.2`: Reserved for DNS-related use; the VPC DNS server is based on the
  primary VPC CIDR plus two
- `10.0.0.3`: Reserved for future use
- `10.0.0.255`: Last address, reserved because broadcast is not supported

The last address is not always `.255`; it depends on the subnet prefix. BYOIP
ranges have documented exceptions.

## IPv4

32-bit address space with scarce public addresses. A VPC's IPv4 CIDR can be
private or public, and public internet access also depends on address mapping,
routing, and security policy.

## IPv6

128-bit address space. VPC IPv6 addresses are globally unique and do not need
NAT for internet reachability, but a route through an internet gateway or
egress-only internet gateway and appropriate security rules are still required.
VPCs and subnets can be dual-stack.

## Default VPC

New accounts normally start with a default VPC in each Region. A deleted
default VPC is not recreated automatically, though an authorized user can
create a new one.

- Has a public default subnet in each Availability Zone
- Has an internet gateway and DNS support
- Default subnets normally auto-assign public IPv4 addresses, but internet
  connectivity still depends on routes and security rules

## Custom VPC

Created by the customer.

- Choose CIDRs, subnets, routing, gateways, endpoints, and security controls
- “Custom VPC” is common terminology rather than a distinct VPC resource type

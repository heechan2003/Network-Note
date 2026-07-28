---
type: concept
domain: cloud
status: imported
aliases:
  - VPC Routing
  - VPC Routing & Internet Access
sources:
  - https://docs.aws.amazon.com/vpc/latest/userguide/configure-subnets.html
  - https://docs.aws.amazon.com/vpc/latest/userguide/subnet-route-tables.html
  - https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-basics.html
  - https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateways-regional.html
  - https://docs.aws.amazon.com/vpc/latest/userguide/egress-only-internet-gateway.html
---

# Amazon VPC Routing and Internet Access

![[Attachments/Cloud/Amazon VPC Routing and Internet Access/Exported image 20260724102835-0.png|F Region Internet VPC www Public Subnet Private Su...]]

## Traffic Flow

One common IPv4 egress path using a zonal public NAT gateway is:

Private instance → subnet route table → public NAT gateway → internet gateway
→ internet.

Other paths include a regional NAT gateway, egress-only internet gateway for
IPv6, proxy, firewall, or private service endpoint.

## Subnet

Smaller network inside a VPC

- E.g. 10.0.0.0/16 into
    - 10.0.1.0/24
    - 10.0.2.0/24
    - 10.0.3.0/24
- Organize workloads
- Improve security
- Separate public and private resources
- Distribute resources across AZs (Subnet belongs to exactly one AZ)

### Public Subnet

AWS classifies a subnet as public when its route table has a direct route to an
internet gateway.

- A typical IPv4 default route is `0.0.0.0/0` → internet gateway
- A resource also needs a public IPv4 address or Elastic IP, suitable security
  rules, and a working return path to communicate with the IPv4 internet; that
  address is a resource property, not part of the subnet definition

### Private Subnet

A private subnet has no direct route to an internet gateway.

- It can have `0.0.0.0/0` routed to a NAT device for outbound IPv4 internet
  access
- An isolated subnet has no route to destinations outside the VPC

## Route Table

Route tables contain destination-and-target rules used by the VPC router.

- Every subnet is explicitly or implicitly associated with exactly one subnet
  route table; one route table can serve multiple subnets
- Longest-prefix match selects the most specific route, followed by documented
  route-priority rules for equal prefixes

### Example

Dest 1.0.0.0/16, Target: local
Dest 0.0.0.0/0, Target: igw-123

### Local Route

Every VPC route table initially has a local route for each VPC CIDR, for
example:

Dest: VPC CIDR (e.g. 10.0.0.0/16), Target: local

- The local route enables routing between subnets; security groups, network
  ACLs, host firewalls, address families, and application listeners can still
  block communication

### Default Route

0.0.0.0/0

## NAT Gateway

Performs network address translation for supported outbound flows.

- A public zonal NAT gateway lets private IPv4 resources initiate internet
  connections and return traffic; it does not accept unsolicited inbound
  internet connections
- A public zonal NAT gateway is created in a public subnet and uses an Elastic
  IP address
- For zonal resilience and to avoid cross-AZ dependencies, deploy one zonal NAT
  gateway per used Availability Zone and route workloads to the local one

![[Attachments/Cloud/Amazon VPC Routing and Internet Access/Exported image 20260724102837-1.png|High Availability Internet www M Region Internet I...]]

### Regional NAT Gateway

Regional NAT gateway that automatically expands across Availability Zones as
workloads appear.

- Uses one regional NAT gateway ID for routes across the VPC and does not
  require a public subnet
- AWS creates a dedicated route table with a preconfigured internet-gateway
  route
- Provides automatic zonal expansion and contraction, although expansion into
  a newly used Availability Zone can take up to 60 minutes
- Does not support private-NAT mode; use zonal NAT gateways for that use case

![[Attachments/Cloud/Amazon VPC Routing and Internet Access/Exported image 20260724102838-2.png|Internet Internet Gateway VPC igw1234 Destination ...]]

## Internet Gateway

Horizontally scaled VPC component that provides a route target for public IPv4
and IPv6 internet connectivity.

- A VPC can have only one internet gateway attached at a time
- A route alone is insufficient: the resource also needs appropriate
  addressing and security policy

### Egress-Only Internet Gateway

Stateful IPv6-only gateway that permits connections initiated from the VPC and
their responses while preventing the internet from initiating connections. A
private subnet typically routes `::/0` to it.

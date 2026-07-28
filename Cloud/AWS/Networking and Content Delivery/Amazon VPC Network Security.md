---
type: concept
domain: cloud
status: reviewed
aliases:
  - VPC Security
sources:
  - https://docs.aws.amazon.com/vpc/latest/userguide/default-security-group.html
  - https://docs.aws.amazon.com/vpc/latest/userguide/creating-security-groups.html
  - https://docs.aws.amazon.com/vpc/latest/userguide/default-network-acl.html
  - https://docs.aws.amazon.com/network-firewall/latest/developerguide/firewall-rules-engines.html
---

# Amazon VPC Network Security

![[Attachments/Cloud/Amazon VPC Network Security/Exported image 20260724102842-0.png|Incoming Request Outgoing Request Subnet Subnet NA...]]

## Traffic Evaluation

VPC routing, gateway attachment, network ACLs, security groups, host firewalls,
and application listeners all affect connectivity. The exact evaluation path
depends on source, destination, direction, middleboxes, and whether traffic
stays within a subnet; there is no universal linear sequence for every packet.

For troubleshooting, verify address assignment and DNS, the relevant route
tables in both directions, gateway or endpoint configuration, network ACLs,
security groups, host firewall, application listener, and return path.

## Security Group

Stateful allow-list firewall associated with supported elastic network
interfaces and resources.

- Often described as resource-level rather than subnet-level
- Return traffic for a tracked allowed flow is permitted without a matching
  rule in the reverse direction, subject to connection-tracking behavior

### Allow Rules Only

A security-group rule cannot explicitly deny traffic.

- Can only allow traffic and implicitly deny everything else
- A newly created non-default security group starts with no inbound rule and an
  allow-all outbound rule
- The VPC's default security group instead allows inbound traffic from
  resources assigned to that same group and allows all outbound traffic

### Reference

Instead of a CIDR, a rule can reference another security group in supported
topologies. This authorizes traffic from or to network interfaces associated
with the referenced group; it does not copy rules from that group.

- Web Tier SG: SG-Web
- Database Tier SG: SG-DB

## NACL (Network ACLs)

Stateless allow-and-deny filter associated with one or more subnets.

- Subnet level firewall
- Stateless: Return traffic needs an explicit matching rule in the other
  direction, including applicable ephemeral ports
- Supports Allow and Deny
- Rules are evaluated by ascending rule number and the first match wins; the
  final `*` rule denies unmatched traffic

### Default

The default network ACL has numbered allow-all inbound and outbound rules,
followed by the immutable `*` deny rules.

### Custom

A new custom network ACL contains only the `*` deny rules until rules are
added.

## Network Firewall

Managed network firewall and intrusion-detection/prevention service for routed
VPC traffic.

- Stateless and stateful rule engines
- Suricata-compatible stateful rules for deep inspection and intrusion
  detection/prevention
- Domain-list filtering for supported traffic
- Requires deliberate symmetric routing through firewall endpoints; merely
  creating a firewall does not place it in the traffic path

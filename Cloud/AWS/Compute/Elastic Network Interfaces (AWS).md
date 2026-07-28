---
type: concept
domain: cloud
status: reviewed
aliases:
  - ENI
  - Elastic Network Interfaces
---

# Elastic Network Interfaces (AWS)

Logical network interface in one Availability Zone and VPC subnet. It can be
attached to supported resources such as EC2 instances.

- Primary private IPv4, one or more secondary IPv4
- Optional IPv6 addresses and IPv4 prefix assignments where supported
- A public IPv4 address or Elastic IP is mapped to a private IPv4 address; it
  is not an additional address configured directly inside the guest interface
- Multiple Elastic IP mappings can be possible when the interface has multiple
  private IPv4 addresses, subject to quotas and resource support
- One or more security groups
- A MAC address
- Bound to AZ

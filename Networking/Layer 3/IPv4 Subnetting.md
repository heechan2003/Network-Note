---
type: concept
domain: networking
status: reviewed
aliases:
  - Subnet
---

# IPv4 Subnetting

**Subnet:** An IP prefix used for one logical network segment; hosts normally
send directly to an on-link destination and use a router for off-link
destinations.
**Subnetting:** Dividing a larger address block into smaller prefixes.

![[Attachments/Networking/IPv4 Subnetting/Exported image 20260724103501-0.png|Screenshot 20250805 at 7.01.48 PM.png]]  

## RFC 1918 IPv4

![[Attachments/Networking/IPv4 Subnetting/Exported image 20260724103506-1.png|IP address range Number of Classful Largest CIDR b...]]  

## Loopback Addresses

`127.0.0.0/8` is reserved for IPv4 loopback. `127.0.0.1` is the conventional
host loopback address used to test the local network stack.
 
## Routing between Subnets

1. Host sends IP packets to host B in another subnet
2. A sends frame to its default route R with
    1. IP dest = B
    2. MAC dest = R
3. Router R forwards to B:
    1. Replaces MAC dest = B's MAC
    2. Keeps original IP addresses unchanged
4. Only MAC addresses change per link; IP stays constant throughout transmission

## CIDR (Classless Inter-Domain Routing)

shorthand to write out IP and subnet mask
 
## Example

Network address: 192.168.50.0  
Subnet Mask: 255.255.255.0
 
CIDR notation: 192.168.50.0/24
 
The `a.b.c.d/x` format says that the first `x` bits form the network prefix. It
replaces historical fixed classful network/host boundaries.

E.g. 223.1.1.2/27 \> 8 subnets of 32 addresses each

## Variable-Length Subnet Masks

Process of creating subnets of different sizes

- Allocate requirements from largest to smallest to reduce fragmentation and
  make alignment errors easier to avoid
 ![[Attachments/Networking/IPv4 Subnetting/Exported image 20260724103508-2.png|Tokyo LAN A Toronto LAN A 110 hosts Pointtopoint c...]]

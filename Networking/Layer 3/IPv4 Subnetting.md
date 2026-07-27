---
type: concept
domain: networking
status: imported
aliases:
  - Subnet
---

# IPv4 Subnetting

**Subnet:** Group of device that can reach each other without a router  
**Subnetting:** Borrowing host bits for smaller subnets / e.g. turning 1 big network into 4 smaller networks which are subnets

![[Attachments/Networking/IPv4 Subnetting/Exported image 20260724103501-0.png|Screenshot 20250805 at 7.01.48 PM.png]]  

## RFC 1918 IPv4

![[Attachments/Networking/IPv4 Subnetting/Exported image 20260724103506-1.png|IP address range Number of Classful Largest CIDR b...]]  

## Loopback Addresses

## 127.0.0.0 - 127.255.255.255 / used to test 'network software stack' on the local device
 
## Routing between Subnets

1. Host sends IP packets to host B in another subnet
2. A sends frame to its default route R with
    1. IP dest = B
    2. MAC dest = R
3. Router R forwards to B:
    1. Replaces MAC dest = B's MAC
    2. Keeps original IP addresses unchanged
4. Only MAC addresses change per link; IP stays constant throughout transmission

## CIDR(Classless Interdomain Routing)

shorthand to write out IP and subnet mask
 
## Example

Network address: 192.168.50.0  
Subnet Mask: 255.255.255.0
 
CIDR notation: 192.168.50.0/24
 
## a.b.c.d/x format, x bit = network portion of address. Replaces fixed network and host id sizes

E.g. 223.1.1.2/27 \> 8 subnets of 32 addresses each

## Variable-Length Subnet Masks

Process of creating subnets of different sizes

- Assign largest subnets to the smallest from start of address
 ![[Attachments/Networking/IPv4 Subnetting/Exported image 20260724103508-2.png|Tokyo LAN A Toronto LAN A 110 hosts Pointtopoint c...]]

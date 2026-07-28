---
type: concept
domain: networking
status: reviewed
aliases:
  - FHRP
  - First Hop Redundancy Protocol
sources:
  - https://www.rfc-editor.org/rfc/rfc5798
---

# First Hop Redundancy Protocols

Computer networking protocol designed to protect the default gateway used on a sub-network by allowing two or more routers to provide backup for that address

![[Attachments/Networking/First Hop Redundancy Protocols/Exported image 20260724103422-0.png|PC4 Gratuitous ARP R2 SW2 SW4 .4 DG Hello! .253 .2...]]  

1. Virtual MAC is generated for the virtual IP configured on two routers
2. Active and Standby routers are elected
3. End hosts in the network are configured to use the virtual IP as their default gateway
4. Active router replies to ARP requests using the virtual MAC address
5. If the active router fails, the standby becomes active. It can send
   gratuitous ARP announcements so hosts refresh ARP state and switches learn
   the virtual MAC on the new port.
6. If the old active router returns, whether it retakes the active role depends
   on priority, ownership, preemption settings, and protocol behavior.
 ![[Attachments/Networking/First Hop Redundancy Protocols/Exported image 20260724103423-1.png|FHRP Terminology Multicast IP Virtual MAC Cisco pr...]]  

## HSRP (Hot Standby Router Protocol)

- Cisco proprietary
- Active, standby routers
- Multiple subnets/VLANS can configure different active router to load balance
- HSRP version 2 expands the group-number range and changes packet and virtual
  MAC formats; IPv6 support is platform and feature dependent
- Multicast IPv4 address
    - v1 = 224.0.0.2
    - v2 = 224.0.0.102
- Virtual Mac address (X = HSRP group numbers)
    - v1 = 0000.0c07.acXX
    - v2 = 0000.0c9f.fXXX

![[Attachments/Networking/First Hop Redundancy Protocols/Exported image 20260724103424-2.png|PC4 R2 .253 SW2 SW4 DG .253 .2 .252 DG STANDBY ACT...]]  

## VRRP (Virtual Router Redundancy Protocol)

IETF-standard first-hop redundancy protocol.
    
- Master, backup routers
- Multiple subnets/VLANS can configure different active router to load balance
- Multicast IPv4 address: 224.0.0.18
- Virtual MAC address:
    - IPv4: `0000.5e00.01XX`
    - IPv6: `0000.5e00.02XX`
    - `XX` is the VRID in hexadecimal

![[Attachments/Networking/First Hop Redundancy Protocols/Exported image 20260724103426-3.png|PC4 R2 .253 SW2 SW4 DG .253 .2 .252 DG BACKUP MAST...]]

## GLBP (Gateway Load Balancing Protocol)

- Cisco proprietary
- Load balances among multiple routers within a single subnet
- 1 AVG (Active Virtual Gateway), up to 4 AVF (Active Virtual Forwarders) assigned by AVG
- Each AVF acts as the default gateway for a portion of hosts in the subnet
- Multicast IPv4 address: 224.0.0.102
- Virtual MAC address: 0007.b400.XXYY (X = GLBP group number, Y = AVF number)

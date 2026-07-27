---
type: concept
domain: networking
status: imported
aliases:
  - FHRP
  - First Hop Redundancy Protocol
---

# First Hop Redundancy Protocols

Computer networking protocol designed to protect the default gateway used on a sub-network by allowing two or more routers to provide backup for that address

![[Attachments/Networking/First Hop Redundancy Protocols/Exported image 20260724103422-0.png|PC4 Gratuitous ARP R2 SW2 SW4 .4 DG Hello! .253 .2...]]  

1. Virtual MAC is generated for the virtual IP configured on two routers
2. Active and Standby routers are elected
3. End hosts in the network are configured to use the virtual IP as their default gateway
4. Active router replies to ARP requests using the virtual MAC address
5. Active router fails, standby becomes active. New active router sends gratuitous ARP (ARP response without request) messages so that switches update their MAC address table
6. Old active router comes back, remains as standby router
    1. Preemption configured \> takes back role
 ![[Attachments/Networking/First Hop Redundancy Protocols/Exported image 20260724103423-1.png|FHRP Terminology Multicast IP Virtual MAC Cisco pr...]]  

## HSRP (Hot Standby Router Protocol)

- Cisco proprietary
- Active, standby routers
- Multiple subnets/VLANS can configure different active router to load balance
- version 1 and version 2: adds IPv6, increased number of groups
- Multicast IPv4 address
    - v1 = 224.0.0.2
    - v2 = 224.0.0.102
- Virtual Mac address (X = HSRP group numbers)
    - v1 = 0000.0c07.acXX
    - v2 = 0000.0c9f.fXXX

![[Attachments/Networking/First Hop Redundancy Protocols/Exported image 20260724103424-2.png|PC4 R2 .253 SW2 SW4 DG .253 .2 .252 DG STANDBY ACT...]]  

## VRRP (Virtual Router Redundancy Protocol)

## Open standard

- ## Open standard
    
- Master, backup routers
- Multiple subnets/VLANS can configure different active router to load balance
- Multicast IPv4 address: 224.0.0.18
- Virtual MAC address: 0000.5300.01XX (VRRP group number)

![[Attachments/Networking/First Hop Redundancy Protocols/Exported image 20260724103426-3.png|PC4 R2 .253 SW2 SW4 DG .253 .2 .252 DG BACKUP MAST...]]

## ￼GLBP (Gateway Load Balancing Protocol)

- Cisco proprietary
- Load balances among multiple routers within a single subnet
- 1 AVG (Active Virtual Gateway), up to 4 AVF (Active Virtual Forwarders) assigned by AVG
- Each AVF acts as the default gateway for a portion of hosts in the subnet
- Multicast IPv4 address: 224.0.0.102
- Virtual MAC address: 0007.b400.XXYY (X = GLBP group number, Y = AVF number)

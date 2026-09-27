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
5. If the active router fails, the standby becomes active
	- sends gratuitous ARP announcements so hosts refresh ARP state and switches learn the virtual MAC on the new port
6. If the old active router returns, whether it retakes the active role depends on priority, ownership, preemption settings, and protocol behavior

![[First Hop Redundancy Protocols-img-20260911-153358.png]]
![[Attachments/Networking/First Hop Redundancy Protocols/Exported image 20260724103423-1.png|FHRP Terminology Multicast IP Virtual MAC Cisco pr...]]
- Election based on higher priority (default 100) > highest IP address
- Preemption: allows a router with higher priority to take back the active/master role once it returns; default enabled/disabled varies by protocol
- Load balancing (HSRP/VRRP): only by running several independent groups and splitting hosts across their virtual IPs / routers must have different priority for each group — unlike GLBP, which balances automatically within one group

**Object (Interface) Tracking**
Group can watch a tracked object (Interface) and react if it goes down
- HSRP: decrement priority, or shut the group down entirely
- VRRP: decrement priority
- GLBP: decrement priority or weighting
- Preemption must be enabled
![[First Hop Redundancy Protocols-img-20260911-150336.png]]

Cisco IOS commands: [[Networking/Cisco IOS/Commands/First Hop Redundancy Protocols (Cisco IOS)|First Hop Redundancy Protocols (Cisco IOS)]]

## HSRP (Hot Standby Router Protocol)
![[Attachments/Networking/First Hop Redundancy Protocols/Exported image 20260724103424-2.png|PC4 R2 .253 SW2 SW4 DG .253 .2 .252 DG STANDBY ACT...]]
Cisco proprietary first-hop redundancy protocol
- 1 Active, 1 Standby, multiple candidates
- HSRP version 2 expands the group-number range and changes packet and virtual MAC formats; IPv6 support is platform and feature dependent
- Preemption disabled by default
- Supports two authentication methods: Plaintext, MD5
- mismatching authentication causes split-brain condition: both router claim active role disrupting client traffic

### HSRP Timers
HSRP uses two timers controlling how quickly standby router takes over
- Hello Timer: How often active router sends hello packets / Default: 3 sec
- Hold Timer: How long a router waits without receiving hello, should always be at least 3x the hello timer / Default: 10 sec
- Both active and standby should be configured with same values / Standby adopts to active if not same

### HSRP States

| State   | Explanation                                                                                                                 |
| ------- | --------------------------------------------------------------------------------------------------------------------------- |
| Initial | First state, configured HSRP and interface was enabled                                                                      |
| Listen  | Router knows virtual IP address, listens hello from other HSRP routers                                                      |
| Speak   | Router sends hello, joins the election (active / standby)                                                                   |
| Standby | Router didn't become active, still sends hello / Moves to Active when hold time expires without receiving hello from Active |
| Active  | Router actively forward packets from client and send hello messages                                                         |
### HSRP Addresses
Multicast Address
- v1 = 224.0.0.2 / UDP port 1985
- v2 = 224.0.0.102 / FF02::66 / UDP port 2029
Virtual Mac address (X = HSRP group numbers)
- v1 = 0000.0c07.acXX (group num: 0 - 255)
- v2 = 0000.0c9f.fXXX (group num: 0 - 4095)
- v2 IPv6 = 0005.73a0.0XXX (group num: 0 - 4095)

## VRRP (Virtual Router Redundancy Protocol)
![[Attachments/Networking/First Hop Redundancy Protocols/Exported image 20260724103426-3.png|PC4 R2 .253 SW2 SW4 DG .253 .2 .252 DG BACKUP MAST...]]
IETF-standard first-hop redundancy protocol
- 1 Master, several Backup routers
- Preemption enabled by default
- Default Timers: Hello 1 sec, Hold 3 sec

### VRRP Address
IP Protocol Number: 112 (no port)
Multicast IPv4 Address: 224.0.0.18 (VRRPv2)
Multicast IPv6 Address: FF02::12 (VRRPv3)
Virtual MAC address: (X = VRID in hexadecimal 1 - 255 / 0 reserved by RFC)
- IPv4: 0000.5e00.01XX
- IPv6: 0000.5e00.02XX

## GLBP (Gateway Load Balancing Protocol)
![[First Hop Redundancy Protocols-img-20260911-164109.png]]
Cisco proprietary
- Multicast IPv4 address: 224.0.0.102
- Virtual MAC address: 0007.b400.XXYY (X = GLBP group number, Y = AVF number)

### GLBP Routers
**Active Virtual Gateway (AVG)**
Assigns virtual MAC address to all other devices running GLBP
- 1 AVG

**Active Virtual Forwarder (AVF)**
All devices become AVF, AVG responds with one of virtual MAC addresses of available AVFs
- Up to 4 AVFs assigned by AVG
- Each AVF acts as the default gateway for a portion of hosts in the subnet

### GLBP Load balancing
Load balances among multiple routers within a single group
- Round-robin: AVG hand out AVF1 Mac address, then 2, then so on
- Host-dependent: Host can use same virtual MAC address on AVF as long as it is reachable
- Weighted: Assign different weights to AVFs to forward more traffic
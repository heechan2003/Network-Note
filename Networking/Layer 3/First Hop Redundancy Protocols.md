---
type: concept
domain: networking
status: reviewed
aliases:
  - FHRP
  - First Hop Redundancy Protocol
sources:
  - https://www.rfc-editor.org/rfc/rfc5798
  - https://www.cisco.com/c/en/us/support/docs/ip/hot-standby-router-protocol-hsrp/10583-62.html
  - https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/lyr3-fwd/fhrp/fhrp-configuration-guide/vrrp.html
commands:
  - "[[Networking/Cisco IOS/Commands/First Hop Redundancy Protocols (Cisco IOS)|First Hop Redundancy Protocols (Cisco IOS)]]"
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
- Preemption: allows a router with higher priority to take back the active/master role once it returns
- Load balancing (HSRP/VRRP): run several groups on the same interface (multiple HSRP / MHSRP), give each router the highest priority in a different group, and split hosts' default gateways across the virtual IPs; preemption lets each router reclaim its group after recovery / unlike GLBP which balances automatically within one group

**Object (Interface) Tracking**
Group can watch a tracked object (Interface) and react if it goes down
- HSRP: tracks objects, or an interface directly with the legacy `standby track` interface form
	- decrement priority, or shut the group down entirely
- VRRP: tracks objects only (an interface must first be wrapped in a `track` object)
	- decrement priority
- GLBP: decrement priority or weighting
- Preemption must be enabled
![[First Hop Redundancy Protocols-img-20260911-150336.png]]

## HSRP (Hot Standby Router Protocol)
![[Attachments/Networking/First Hop Redundancy Protocols/Exported image 20260724103424-2.png|PC4 R2 .253 SW2 SW4 DG .253 .2 .252 DG STANDBY ACT...]]
Cisco proprietary first-hop redundancy protocol
- 1 Active, 1 Standby, multiple candidates
- Virtual IP must be unique: different from every router's real interface IP
- HSRP version 2 expands the group-number range and changes packet and virtual MAC formats; IPv6 support is platform and feature dependent
- Preemption disabled by default
- Supports two authentication methods: Plaintext, MD5
- mismatching authentication causes split-brain condition: both router claim active role disrupting client traffic
- mismatching versions also causes split-brain: v1 and v2 do not interoperate 
	- each report other's virtual MAC as a duplicate of the virtual IP

### HSRP Timers
HSRP uses two timers controlling how quickly standby router takes over
- Hello Timer: How often active router sends hello packets / Default: 3 sec
- Hold Timer: How long a router waits without receiving hello, should always be at least 3x the hello timer / Default: 10 sec
- Both active and standby should be configured with same values / Standby adopts to active if not same

### HSRP States

| State   | Explanation                                                                                                                 |
| ------- | --------------------------------------------------------------------------------------------------------------------------- |
| Initial | First state, configured HSRP and interface was enabled                                                                      |
| Learn   | Virtual IP not configured locally and not yet learned / waits for a hello from the active router                            |
| Listen  | Router knows virtual IP address, listens hello from other HSRP routers                                                      |
| Speak   | Router sends hello, joins the election (active / standby)                                                                   |
| Standby | Router didn't become active, still sends hello / Moves to Active when hold time expires without receiving hello from Active |
| Active  | Router actively forward packets from client and send hello messages                                                         |
### HSRP Addresses
Multicast Address
- v1 = 224.0.0.2 / UDP port 1985
- v2 IPv4 = 224.0.0.102 / UDP port 1985
- v2 IPv6 = FF02::66 / UDP port 2029
Virtual Mac address (X = HSRP group number in hexadecimal, for example group 10 = 0000.0c07.ac0a in v1, 0000.0c9f.f00a in v2)
- v1 = 0000.0c07.acXX (group num: 0 - 255)
- v2 = 0000.0c9f.fXXX (group num: 0 - 4095)
- v2 IPv6 = 0005.73a0.0XXX (group num: 0 - 4095)

## VRRP (Virtual Router Redundancy Protocol)
![[Attachments/Networking/First Hop Redundancy Protocols/Exported image 20260724103426-3.png|PC4 R2 .253 SW2 SW4 DG .253 .2 .252 DG BACKUP MAST...]]
IETF-standard first-hop redundancy protocol
- 1 Master, several Backup routers
- Preemption enabled by default
- Virtual IP can be the same as a router's real interface IP: that router is the address owner, fixed priority 255 (tracking cannot lower it), master when up

### VRRP Timers
Master sends an advertisement every 1 sec (default)
- No configurable hold timer: backup declares master down after Master Down Interval = 3 × advertisement interval + skew time
- Skew time = (256 − priority) / 256 × advertisement interval / higher-priority backup waits less, so the best backup takes over first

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
- Multicast IPv4 address: 224.0.0.102 / UDP port 3222
- Virtual MAC address: 0007.b400.XXYY (X = GLBP group number, Y = AVF number)

### GLBP Routers
**Active Virtual Gateway (AVG)**
Assigns virtual MAC address to all other devices running GLBP
- 1 AVG: next-highest priority becomes the Standby Virtual Gateway and takes over if the AVG fails

**Active Virtual Forwarder (AVF)**
AVG responds to ARP with one of virtual MAC addresses of available AVFs
- Up to 4 AVFs assigned by AVG (AVG can be one) / extra members become secondary virtual forwarders that take over if an AVF fails
- Each AVF acts as the default gateway for a portion of hosts in the subnet

### GLBP Load balancing
Load balances among multiple routers within a single group
- Round-robin: AVG hand out AVF1 MAC address, then 2, then so on (default)
- Host-dependent: Same host can use same virtual MAC address on AVF as long as it is reachable
- Weighted: Assign different weights to AVFs to forward more traffic
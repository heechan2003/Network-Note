---
type: concept
domain: networking
status: reviewed
aliases:
  - Data Plane
  - Forwarding Plane
  - Control Plane
  - Management Plane
---

# Network Planes
![[Exported image 20260724140818-0.png|R1 R2 Management Management Plane Plane Configurat...]]

## Data Plane / Forwarding Plane
All tasks involved in forwarding user data/traffic from one interface to another
- Router/Switch forwarding
- Encapsulation/De-encapsulation
- Denying/Dropping packets
 
## Control Plane
Functions that learn topology and reachability, run control protocols, and
program forwarding state.
- Examples include routing protocols, ARP/ND processing, and spanning tree
- General-purpose CPUs normally run control protocols, while forwarding ASICs apply the programmed result at line rate
- Exact-match Layer 2 MAC tables are commonly implemented with CAM or hash tables
- TCAM supports ternary matches and is commonly used for ACLs and prefix/policy lookups
 
## Management Plane
Performs Overhead work / Consists of protocols that are used to manage devices
- SSH/Telnet, Syslog, SNMP, NTP
- Usually managed by CPU
 

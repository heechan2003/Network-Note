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

## Data Plane
Forwarding Plane  / All tasks involved in forwarding user data/traffic from one interface to another
- Router/Switch forwarding
- Encapsulation/De-encapsulation
- Denying/Dropping packets

**ASICs**
Application-specific integrated circuits that forward packets in hardware at line rate
- Apply the forwarding state the control plane programmed
- Software-only platforms forward on the CPU instead at much lower rates

**CAM / TCAM**
Hardware lookup tables the ASICs search on every packet
- CAM (or hash table): exact-match lookups, such as the MAC address table
- TCAM: value + mask (ternary) matches, such as ACLs, QoS, and longest-prefix route lookups
 
## Control Plane
Functions that learn topology and reachability, run control protocols, and
program forwarding state
- Examples include routing protocols, ARP/ND processing, and spanning tree
- Runs on the general-purpose CPU, then programs the result into data plane tables (RIB to FIB)
 
## Management Plane
Performs Overhead work / Consists of protocols that are used to manage devices
- SSH/Telnet, Syslog, SNMP, NTP
- Usually managed by CPU
 

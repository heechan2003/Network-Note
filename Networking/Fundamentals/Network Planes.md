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

### Forwarding Tables
CEF builds from control plane tables so packets are forwarded without per-packet CPU work
- Each FIB entry points to its next hop's adjacency entry: FIB decides where the packet goes, the adjacency supplies the Layer 2 header (many prefixes can share one adjacency)

**FIB (Forwarding Information Base)**
built from the RIB with recursive next hops already resolved to an outgoing interface
- FIB programmed into TCAM on multilayer switches

**Adjacency table**
built from the ARP table
holds the Layer 2 rewrite (destination and source MAC) for each next hop
 
## Control Plane
Functions that learn topology and reachability, run control protocols, and
program forwarding state
- Examples include routing protocols, ARP/ND processing, and spanning tree
- Runs on the general-purpose CPU, then programs the result into data plane tables (RIB to FIB)

**RIB (Routing Information Base) (routing table)**
best routes from connected, static, and routing protocol sources
- Next hops can be recursive, such as a BGP next hop that must itself be looked up in the RIB
 
## Management Plane
Performs Overhead work / Consists of protocols that are used to manage devices
- SSH/Telnet, Syslog, SNMP, NTP
- Usually managed by CPU
 

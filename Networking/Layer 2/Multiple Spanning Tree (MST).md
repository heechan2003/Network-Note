---
type: concept
domain: networking
status: draft
---

# Multiple Spanning Tree (MST)
[[Networking/Layer 2/Spanning Tree Protocol (STP)|Spanning tree]] variant, built on [[Networking/Layer 2/Rapid Spanning Tree Protocol (RSTP)|RSTP]], that allows you to map multiple VLANs to a single STP instance
- Many local trees (per-VLAN, per-Instance) MSTI
- Single common external tree (CIST) CST + IST

![[Multiple Spanning Tree (MST)-img-20260801-154040.png]]

Cisco IOS commands: [[Networking/Cisco IOS/Commands/STP (Cisco IOS)#MST|MST (Cisco IOS)]]

## MST Regions
Switches with same attributes configured
- MST case-sensitive configuration name: Default empty name
- MST configuration revision number: Default revision 0
- VLAN-to-instance mapping table: Default All VLANs mapped to IST (MSTI 0)

### Instances
Groups VLANs into instances where multiple VLANs share STP calculation
* MSTI (Multiple Spanning Tree Instance)
* Each MSTI can have different root bridge, allowing load balancing
* e.g. MSTI 1: VLAN 100 - 200 / MSTI 2: VLAN 201 - 300
* VLANs sharing an MST instance must share the same usable trunk topology

### CIST
Complete network wide backbone tree: CST + each region's IST

![[Multiple Spanning Tree (MST)-img-20260801-163822.png]]

**Internal Spanning Tree (IST)**
Instance 0
- Represents MST region as a single local bridge to external networks
- Mandatory in every MST region
- Connects MST region to external CIST
- RSTP based
- Carries VLANs mapped to MSTI 0
- Regional Root: switch in MST region with best path to CIST root

**Common Spanning Tree (CST)**
Single Topology outside/between MST regions and legacy STP switches
* Single External Spanning Tree
* Not Per-VLAN or Per-Instance

## MST Interoperability
Inside an MST, multiple spanning trees exist, the entire region looks like one large switch
* Boundary port is a port connected to another MST, RSTP switch, STP switch and another PVST+ environment
	* does not advertise internal MST instances
* Region participates externally using CIST
![[Multiple Spanning Tree (MST)-img-20260801-154841.png]]

### MST Region to MST Region
* Exchanges CIST information
* MSTI information doesn't cross boundary
* Each region appear as logical bridge to another region

### MST Region to RSTP Switch
MST is based on RSTP so interoperability is straightforward
* Exchanges CIST information
* RSTP sees MST region as one bridge
* MST region's internal MSTIs follow forwarding decision made by CIST topology

### MST Region to Legacy Switch
Convergence is slower
* RSTP-style behavior can't operate fully across legacy connection
* MST region appears as one bridge

### MST Region to PVST+ Environment
PVST+ runs separate spanning tree for every VLAN, MST region boundary port does not expose MSTI information
- Every PVST VLANs crossing MST-PVST boundary must be consistent with the single CIST topology

**PVST Simulation**
Cisco interoperability mechanism used on MST boundary port connected to PVST+  / Rapid PVST+ domain
1. MST boundary switch detects PVST BPDUs
2. PVST+ expects one BPDU per VLAN
3. MST switch replicates MST0/CIST information to PVST-compatible BPDUs for each allowed VLAN
4. PVST+ switch processes each VLAN normally, sends one BPDU per VLAN
5. MST switch checks received PVST BPDUs for consistency
	1. VLAN 1 is used for CST/CIST root and port-role selection
	2. VLAN 2+ must not require a port role that conflicts with VLAN 1/CIST topology
	3. Conflict places the boundary port into PVST simulation-inconsistent blocking state

**Root placement rule**
Whichever domain owns the CIST root must appear superior consistently across all PVST VLANs
- CIST root on PVST: VLANS 2+ must have lower priorities than VLAN 1 / CIST root
- CIST root on MST: VLANS 2+ must have higher priorities than CIST root

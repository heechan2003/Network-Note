---
type: concept
domain: networking
status: draft
aliases:
  - VXLAN
  - Virtual Extensible Local Area Network
sources:
  - https://www.rfc-editor.org/rfc/rfc7348
---

# Virtual Extensible LAN (VXLAN)
Tunneling protocol that tunnels Ethernet traffic over IP network
- MAC-in-IP/UDP encapsulation: original Ethernet frame carried inside an outer IP/UDP header
- Builds an Overlay Layer 2 network across a routed Layer 3 underlay
- Each overlay is called a VXLAN segment
- UDP destination port 4789

### Traditional Layer Two Issues
Issues addressed by VXLAN
- Most issues are caused by server virtualization

| Issue          | Problem                                                                 |
| -------------- | ----------------------------------------------------------------------- |
| VLAN limit     | 12-bit VLAN ID caps out at 4094                                         |
| MAC table size | Every VM and container needs an entry / beyond traditional switch scale |
| STP link waste | Blocks redundant links to prevent loops / waste capacity                |
| No ECMP        | Spanning tree forwards on one path / no load-balance                    |
| Host mobility  | Difficult for VM's Layer 2 identity to move between racks or sites      |

## VNI (VXLAN Network Identifier)
24-bit segment identifier in the VXLAN header
- Provides segmentation for Layer 2 and Layer 3 traffic / similar to VLAN ID
- Supports up to up to 16 million segments
- Carried in the VXLAN shim header that wraps the original inner Ethernet frame

## VTEP (VXLAN Tunnel Endpoint)
Device that originates or terminates VXLAN tunnels
- maps Layer 2 and Layer 3 traffic to a VNI

### VTEP Forms
**Software (Host-based)**
Hypervisors using virtual switches supporting VXLAN
![[Virtual Extensible LAN (VXLAN)-img-20260928-004444.png]]

**Hardware (Gateway)**
VXLAN Gateway: Router, Switch, Firewall supporting VXLAN
- Combines VXLAN Segment to classic VLAN segment into one Layer 2 domain / Devices that can't support VXLAN reach hosts on VXLAN segment
![[Virtual Extensible LAN (VXLAN)-img-20260928-004449.png]]

### VTEP Interfaces
VTEP IP Interface: Connects VTEP to underlay network with unique IP address
- Core-facing / Encapsulates, decapsulates Ethernet frames
VNI Interface: Virtual interface that keeps network traffic separated on physical interface

![[Virtual Extensible LAN (VXLAN)-img-20260928-005100.png]]
VTEP can have multiple VNI Interfaces, but associate with same VTEP IP interface
- Three VTEP devices, each VTEP has VTEP IP interface connected to underlay
- All VTEP devices have VNI interface for VNI 5012 to create layer 2 segment
- VTEP1 and VTEP2 also have VNI 5013 to create another layer 2 segment

## VXLAN Packet
![[Virtual Extensible LAN (VXLAN)-img-20260928-004032.png]]

| Header                      | Contents                                                                  |
| --------------------------- | ------------------------------------------------------------------------- |
| Outer IP header             | Source and destination VTEP IP addresses (underlay addressing)            |
| Outer UDP header            | Destination port 4789 / source port varies per flow for ECMP load sharing |
| VXLAN header                | Flags and the 24-bit VNI                                                  |
| Original Ethernet header    | Inner source and destination MAC addresses, as sent by the endpoint       |
| Original IP header and data | Unmodified payload from the endpoint                                      |
H1/H2 regular hosts unaware of VXLAN / VTEP1/VTEP2 gateways
![[Virtual Extensible LAN (VXLAN)-img-20260928-010151.png]]
1. H1 transmits Ethernet frame destined to H2
2. VTEP1 receives Ethernet frame on its VNI interface
	1. Lookup VNI to which H1 is attached
	2. Find mapping destination MAC address and remote VTEP IP address
	3. Add VXLAN header (VNI 5012)
	4. Add UDP header
	5. Add Outer IP header (VTEP IP address of VTEP1 and VTEP2)
	6. Transmit IP packet on Underlay network
3. VTEP2 receives IP packet on VTEP interface
	1. Decapsulate IP packet
	2. Verify whether VNI is correct / check if there is host that uses destination MAC address
	3. Forward Original Ethernet frame to H2
4. H2 receives Ethernet frame

## VXLAN Control Plane
Each VTEP has VXLAN mapping table that maps destination MAC Addresses to remote VTEP IP Addresses
- VXLAN defines only the data plane / Cisco supports four options for control plane solution

| Control plane                | Typical use                                                                                                        |
| ---------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| Multicast underlay           | Flood-and-learn                                                                                                    |
| Static unicast VXLAN tunnels | Manually configured peer VTEPs                                                                                     |
| MP-BGP EVPN                  | avoids flooding by advertising MAC and IP reachability in BGP (Data center and private cloud) / most common choice |
| LISP                         | Campus environments (used by SD-Access)                                                                            |

### Flood and Learn
Default behavior when no control plane advertises MAC-to-VTEP mappings
1. VTEP receives unknown unicast or broadcast traffic from a local host
2. VTEP encapsulates it and floods it to the VNI's multicast group reaching every VTEP participating in that VNI
	- Each VNI maps to a multicast group / VTEP devices join the multicast group
3. Each receiving VTEP inspects the inner source MAC and the outer source VTEP IP then learns that mapping
4. Return traffic to that MAC can now be sent as VXLAN unicast directly to the learned VTEP instead of being flooded

**Underlay Multicast Requirements (Cisco IOS XE)**
Every VTEP is both a source and a receiver for its VNI's multicast group
- Bidirectional PIM: fits many-to-many pattern with only (\*, G) state
- PIM sparse mode: builds (S, G) state per sending VTEP
	- Every Layer 3 underlay interface including the loopback used as the NVE source interface (VTEP traffic is sourced from it)
- LAN-facing interfaces stay out of the multicast configuration
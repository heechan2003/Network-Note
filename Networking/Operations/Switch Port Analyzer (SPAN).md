---
type: concept
domain: networking
status: draft
aliases:
  - SPAN
  - RSPAN
  - ERSPAN
sources:
  - https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9300/software/release/17-12/configuration_guide/nmgmt/b_1712_nmgmt_9300_cg/configuring_span_and_rspan.html
commands:
  - "[[Networking/Cisco IOS/Commands/SPAN (Cisco IOS)|SPAN (Cisco IOS)]]"
---

# Switch Port Analyzer (SPAN)
Copies traffic from one or more source ports, VLANs, or an EtherChannel to a destination port without disrupting the switching of the original traffic
- analysis by a packet capture, IDS/IPS, or sniffer

## Session Components
![[Switch Port Analyzer (SPAN)-img-20260921-175902.png]]
- Source: traffic is copied
	- ports, VLANs, EtherChannel
	- Single session's sources must be all ports or all VLANs
	- Layer 2 frames (CDP, VTP, DTP, BPDUs) are not copied by default
	- Trunk source port copies all VLANs by default / VLAN filtering optionally limits it to selected VLANs (port-based sessions only)
- Destination: port that receives the copied traffic
	- stops participating in normal switching and STP while acting as a SPAN destination
	- incoming traffic is dropped by default unless ingress forwarding is enabled on the destination port
	- can only serve one session, can't also be a source port in another session
- Direction: Rx (ingress), Tx (egress), or both

## Remote SPAN (RSPAN)
![[Switch Port Analyzer (SPAN)-img-20260921-180316.png]]
Extends SPAN across multiple switches using a dedicated RSPAN VLAN carried over trunk links
- Source switch copy matched traffic into the RSPAN VLAN instead of a local destination port
- The RSPAN VLAN is reserved for mirrored traffic and floods to all trunk ports carrying it
	- Access ports assigned to the RSPAN VLAN become inactive
- Destination switch runs a monitor session that copies traffic from the RSPAN VLAN to a local destination port
- Layer 2 only: RSPAN cannot cross a Layer 3 boundary

## Encapsulated Remote SPAN (ERSPAN)
![[Switch Port Analyzer (SPAN)-img-20260921-181548.png]]
Encapsulates copied traffic using GRE over IP
- routed across a Layer 3 network to a remote destination
- Requires platform support
- The destination can be off-box and off-subnet, unlike SPAN/RSPAN, since it is reached by ordinary IP routing

### Session Components
**Source**
- Session number: local to each device
- List of source interfaces/VLANs to be monitored
- Traffic directions (rx/tx/both)
- Destination IP address of GRE Tunnel
- Origin IP address used as source of GRE Tunnel
- ERSPAN ID (`erspan-id`): must match the destination session

**Destination**
- Session number: local to each device
- Destination Interfaces to forward traffic
- Source IP address: match with source session destination IP address
- ERSPAN ID (`erspan-id`): must match the source session
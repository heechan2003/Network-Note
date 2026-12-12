---
type: concept
domain: networking
status: reviewed
aliases:
  - LAG
  - Link Aggregation Group / EtherChannel
commands:
  - "[[Networking/Cisco IOS/Commands/Link Aggregation and EtherChannel (Cisco IOS)|Link Aggregation and EtherChannel (Cisco IOS)]]"
---

# Link Aggregation and EtherChannel
Groups multiple interfaces together to act as a single interface
- Traffic among the EtherChannel will be load balanced among the physical interfaces in the group

## Load-Balancing
Load Balances based on Flows
- Packets belonging to the same flow use the same member link, preserving packet order
- Not per-packet round robin: a hash pins each flow to one link
- Hash on whichever field changes the most in the traffic this switch sends

### Flow
Communication between two nodes in the network
- Frames in the same flow will be forwarded using the same physical interface
- Multiple flows with different hash values to use the aggregate capacity
- Few flows, low-diversity hash inputs can map traffic unevenly
 
### Selection Calculation
Calculates a deterministic hash using selected header fields
Possible hash inputs that can be used
- Source MAC: Default
- Dest MAC
- Source Mac and Dest MAC
- Source IP
- Dest IP
- Source and Dest IP

## Configuration
Member interfaces must have compatible configurations. A mismatched interface
can be suspended or excluded from the channel group.
- duplex
- speed
- switchport mode (access/trunk)
- compatible interface types
- consistent MTU
- same allowed VLAN

Server NIC team on switch ports that are not bundled: the same MAC is learned on both ports and flaps between them (`%SW_MATM-4-MACFLAP_NOTIF`)
 
### PAgP (Port Aggregation Protocol)
Dynamically negotiates the creation/maintenance of the EtherChannel
- Cisco Proprietary Protocol
- Does not interoperate with LACP: both ends must run the same protocol, so a bundle negotiated with PAgP means the neighbor also runs PAgP
- Up to 8 compatible ports

**Setting**
- Silent: Default, Allows PAgP formation without receiving PAgP packets
- Non-Silent: Require incoming PAgP packets before formation
	- Neighbor device is expected to support PAgP
	- Error checking

### LACP (Link Aggregation Control Protocol)
Dynamically negotiates creation and maintenance of the link aggregation.
- Industry-standard protocol specified by IEEE 802.1AX (formerly IEEE 802.3ad)
- Bundle up to 16 ports / Support up to 8 selected member links in one  EtherChannel and may keep additional LACP links in standby

**LACPDU**
LACP expects every link on one EtherChannel to connect to same logical remote device identified by partner system ID (system priority + MAC address)
* If one member shows different partner system ID, that link is reaching another switch or another logical LACP system
* system ID also used to select controlling system
* controlling system use port priorities and port numbers to select active ports for the channel / Lower port priority preferred (default 32768)

**Intervals**
- Normal: one LACPDU every 30 seconds, timeout after 90 seconds
- Fast: one LACPDU every 1 second, timeout after 3 seconds

### Static EtherChannel
Uses no negotiation protocol and both ends must be configured consistently
- miswiring or configuration mismatch can create forwarding problems that LACP would otherwise detect

![[Attachments/Networking/Link Aggregation and EtherChannel/Exported image 20260724103736-0.png|ASW1 Po1 DSW1 GO0 GOO GO1 GO1 GO2 GO2 G03 GO3 .1 ....]]
- For a routed EtherChannel, configure the IP address on the port-channel interface. A Layer 2 EtherChannel instead carries access or trunk VLANs.
- up to 8 compatible ports
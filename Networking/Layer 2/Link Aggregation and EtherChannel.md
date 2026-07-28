---
type: concept
domain: networking
status: imported
aliases:
  - LAG
  - Link Aggregation Group / EtherChannel
---

# Link Aggregation and EtherChannel

Groups multiple interfaces together to act as a single interface

- Traffic among the EtherChannel will be load balanced among the physical interfaces in the group
 
## Load-Balancing

Load Balances based on Flows
 
### Flow

Communication between two nodes in the network

- Frames in the same flow will be forwarded using the same physical interface
 
### Selection Calculation

Possible inputs that can be used

- Source MAC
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
- same allowed VLAN
 
### PAgP (Port Aggregation Protocol)

Dynamically negotiates the creation/maintenance of the EtherChannel

- Cisco Proprietary Protocol
 
### LACP (Link Aggregation Control Protocol)

Dynamically negotiates creation and maintenance of the link aggregation.

- Industry-standard protocol specified by IEEE 802.1AX (formerly IEEE
  802.3ad)
- Cisco platforms commonly support up to eight selected member links in one
  EtherChannel and may keep additional LACP links in standby; exact limits
  vary by platform

### Static Etherchannel

Uses no negotiation protocol. Both ends must be configured consistently, so a
miswiring or configuration mismatch can create forwarding problems that LACP
would otherwise detect.
 ![[Attachments/Networking/Link Aggregation and EtherChannel/Exported image 20260724103736-0.png|ASW1 Po1 DSW1 GO0 GOO GO1 GO1 GO2 GO2 G03 GO3 .1 ....]]

- For a routed EtherChannel, configure the IP address on the port-channel
  interface. A Layer 2 EtherChannel instead carries access or trunk VLANs.

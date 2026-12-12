---
type: concept
domain: networking
status: reviewed
aliases:
  - Switch
  - Bridge
sources:
  - https://www.cisco.com/c/en/us/products/collateral/switches/catalyst-9000/nb-06-cat-9k-stack-wp-cte-en.html
commands:
  - "[[Networking/Cisco IOS/Commands/MAC Address Table (Cisco IOS)|MAC Address Table (Cisco IOS)]]"
---

# Network Switch (Bridge)
Link layer device, stores, filters and forwards frames
- Self Learning: learns which MAC addresses are reachable via ports / Switch table is filled
- Cisco Console Port: USB or RJ45
    - Parity: None
    - Default Speed: 9600 bits per sec

**Forwarding logic**
- Learn Sender's MAC & PORT
- Lookup dest MAC in table
	- If found, forward to specific port
	- Not found, flood all except host sending frame to switch

|Frame Type|Switch Behavior|
|---|---|
|Unicast frame|Frame destined for a single target|
|Unknown Unicast frame|Frame that doesn't exist on MAC table, FLOOD|

## Network Interface
Defined boundary, a doorway between a device's internal OS and the external world of cables and radio waves

| Component         | Description                                                                                                                                                                              |
| ----------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Hardware          | NIC (Network Interface Card)                                                                                                                                                             |
| Logical component | The interface has a MAC address for local-link delivery and one or more network-layer addresses such as IPv4 or IPv6<br>IP configuration is not inherently derived from the MAC address. |
 
## Switch Functions
| Switch Function | Description                                                                                                                                            |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Frame flooding  | Flood broadcasts and unknown unicasts to eligible ports in the VLAN, except the ingress port; multicast handling depends on snooping and configuration |
| Frame Filtering | Switch decides not to forward the frame                                                                                                                |
| Frame Switching | Standard, Switch finds dest MAC address and forwards                                                                                                   |

## Switch Form Factors
| Form factor         | Description                                                                                                 | Control-plane redundancy                                                                              |
| ------------------- | ----------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| Fixed-configuration | Set port count in one non-expandable unit; typical access layer (Catalyst 9200, 9300)                       | Only by adding a second unit and stacking                                                             |
| Stackable           | Fixed switch with dedicated stack ports joining several units into one logical switch (StackWise)           | Stack elects an active and a standby member                                                           |
| Modular / chassis   | Chassis populated with line cards, one or two supervisor modules, and redundant power (Catalyst 9400, 9600) | Two supervisors run [[Networking/Fundamentals/Stateful Switchover (SSO)\|SSO]] within the one chassis |
Modular chassis can hold two supervisors directly
- StackWise Virtual and VSS extend the same active/standby model across two separate chassis

## Catalyst 9300
Modern, stackable Cisco enterprise switch family commonly used at access layer

### IOS XE
Network operating system on the switch
- CLI, Configuration System, Routing/Switching protocols, monitoring and automation

## Switch Stacking
Combining multiple physical switches to operate as one logical device with a single control and management plane
- Traditional distribution runs two independent switches causing
	- STP block redundant uplinks
	- First hop redundancy protocol is needed for gateway redundancy

### Cisco StackWise
![[Network Switch (Bridge)-img-20261026-191826.png]]
Access-layer switches (Catalyst 9300) joined by dedicated stack cables (StackWise cable) in a ring
- One control plane, configuration, management IP for whole stack
- One member is active (stack master), another is standby
- backplane ring carries inter-member traffic
- One broken stack cable opens the ring: stack keeps working as a chain at half bandwidth (`show switch stack-ring speed` shows `Half`)
- Cross-stack EtherChannel: One EtherChannel with member links on different stack members
![[Network Switch (Bridge)-img-20260909-160536.png]]

**Cisco StackWise Virtual**
Two chassis switches (Catalyst 9500/9600) bonded into one logical switch over StackWise Virtual Link (SVL): built from standard high-speed ports
![[Network Switch (Bridge)-img-20261002-232819.png]]
- Successor of legacy Catalyst 6500 Virtual Switching System (VSS): uses Virtual Switch Link (VSL)
- Dual-active detection (DAD) link detects SVL failure, both peer assumes active role
- Link Management Protocol (LMP): runs on each SVL link as it comes up
	- verifies bidirectional forwarding
	- rejects unidirectional links
	- monitors link health with periodic hellos
- Multichassis EtherChannel (MEC): One EtherChannel with member links on both chassis / the connected device sees a single switch

---
type: concept
domain: networking
status: reviewed
aliases:
  - Switch
  - Bridge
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
| Form factor         | Description                                                                                                 | Control-plane redundancy                       |
| ------------------- | ----------------------------------------------------------------------------------------------------------- | ---------------------------------------------- |
| Fixed-configuration | Set port count in one non-expandable unit; typical access layer (Catalyst 9200, 9300)                       | Only by adding a second unit and stacking      |
| Stackable           | Fixed switch with dedicated stack ports joining several units into one logical switch (StackWise)           | Stack elects an active and a standby member    |
| Modular / chassis   | Chassis populated with line cards, one or two supervisor modules, and redundant power (Catalyst 9400, 9600) | Two supervisors run SSO within the one chassis |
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
Access-layer switches (Catalyst 9300) joined by dedicated stack cables (StackWise cable) in a ring
- One control plane, configuration, management IP for whole stack
- One member is active (stack master), another is standby
- backplane ring carries inter-member traffic
- Cross-stack EtherChannel: One EtherChannel with member links on different stack members
![[Network Switch (Bridge)-img-20260909-160536.png]]

**Cisco StackWise Virtual**
Two chassis switches (Catalyst 9500/9600) bonded into one logical switch over StackWise Virtual Link (SVL): built from standard high-speed ports
![[Network Switch (Bridge)-img-20261002-232819.png]]
- Successor of legacy Catalyst 6500 Virtual Switching System (VSS): uses Virtual Switch Link (VSL)
- Dual-active detection (DAD) link detects SVL failure, both peer assumes active role
- Multichassis EtherChannel (MEC): One EtherChannel with member links on both chassis / the connected device sees a single switch

### Stateful Switchover (SSO) / Non-Stop-Forwarding (NSF)
SSO/NSF is a layer that sits underneath stacking and chassis virtualization
- SSO: Control-plane Redundancy Mode
	- Two control plane instances: One active, One Hot standby
- NSF: Keeps data plane forwarding from existing FIB while control plane re-converges after an SSO switchover
- Gap: Routing protocol sessions die with the old active control plane
	- neighbors declare adjacency down and remove routes through the device, traffic stops arriving even though NSF keeps device forwarding

**Graceful Restart (GR)**
Neighbors keep using the restarting router's routes until it recovers
- Routing protocol extension requiring GR-aware neighbors

**Nonstop Routing (NSR)**
Standby already holds the routing protocol sessions and neighbors never notice the switchover
- No neighbor support needed / costs CPU and memory for constant state syncing

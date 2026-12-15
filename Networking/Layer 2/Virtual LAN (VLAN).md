---
type: concept
domain: networking
status: reviewed
aliases:
  - VLAN
  - VLAN (Virtual LAN)
commands:
  - "[[Networking/Cisco IOS/Commands/VLAN (Cisco IOS)|VLAN (Cisco IOS)]]"
---

# Virtual LAN (VLAN)
Group of devices in the same broadcast domain, separated logically instead of physically
- Cisco Proprietary Trunking Protocol = ISL (Inter-Switch Link)
![[Attachments/Networking/Virtual LAN (VLAN)/Exported image 20260724103557-0.png|Local Area Networks A group of devices in the same...]]
- A Layer 3 router or multilayer switch is required for communication between VLANs
- Configured on switches on a per-interface basis

## IEEE 802.1Q (dot1q)
Industry Standard Trunking Protocol
- VLAN Pruning: Decides which trunks can physically carry those VLANs

|Port Type|Behavior|
|---|---|
|Access ports|Normally carry untagged traffic for one data VLAN|
|Trunk ports|Carry multiple VLANs. Frames are normally tagged, except that a native VLAN is untagged by default on many Cisco platforms.|

![[Attachments/Networking/Virtual LAN (VLAN)/Exported image 20260724103559-1.png|802.1Q FRAME Preamble Dest Mac Source Mac Tag Type...]]![[Attachments/Networking/Virtual LAN (VLAN)/Exported image 20260724103602-2.png|16 bits 3 1 bits bit 12 bits TCI TPID PCP DEI VID]]

| Tag Field                          | Purpose or Value                                                                                          |
| ---------------------------------- | --------------------------------------------------------------------------------------------------------- |
| **TPID (Tag Protocol Identifier)** | Commonly `0x8100` for an 802.1Q customer VLAN tag; provider bridging can use other TPIDs such as `0x88A8` |
| **TCI (Tag Control Information)**  |                                                                                                           |
| PCP (Priority Code Point)          | Class of Service priority<br>Value 0 - 7                                                                  |
| DEI (Drop Eligible Indicator)      | Marks traffic as eligible for preferential dropping during congestion                                     |
| VID (VLAN Id)                      | VLAN ID. Identifies the VLAN the frame belongs to                                                         |
 
### Default VLAN
VLAN 1 on Cisco switches
- All ports belong to VLAN 1 in the default configuration
- Cannot be deleted or renamed
- keep user data out of VLAN 1, since every unconfigured port lands there
- Cannot be avoided entirely: CDP, VTP, PAgP, and DTP still use VLAN 1 on trunks even after the native VLAN is changed
- VLANs 1002–1005, 4095 are legacy default/reserved VLANs on many Catalyst platforms

### Native VLAN
- VLAN 1 by default as native VLAN on all trunk ports
- VLAN 0 priority tagged-traffic with no VLAN membership
    - 802.1Q tag carries only CoS / switch places the frame in the port's access or native VLAN and keeps the CoS
    - e.g. IP phone with `switchport voice vlan dot1p` sends voice as VLAN 0, CoS 5
- Switch doesn't add 802.1Q tag to frames in native VLAN
- Native VLAN match on each port is important
    - A native VLAN mismatch can misclassify untagged traffic, leak traffic between VLANs, or create spanning-tree inconsistency; CDP may report it

### Other VLANs
**Extended VLAN**
VLAN 1006 - 4094
**Private VLAN**
**Remote-Span VLAN**
 
## Inter-VLAN Routing
### One connection per VLAN routing
![[Attachments/Networking/Virtual LAN (VLAN)/Exported image 20260724103603-3.png|VLAN Configuration eremys R1 Sales Engineering 7 1...]] 
### Router on a Stick (ROAS)
- Route between multiple VLANs using a single interface on a router and switch
- Switch interface is configured as a regular trunk
- Router interface is configured using subinterfaces / VLAN tag and IP address of each subinterfaces
 
### Multilayer Switch
Capable of both switching AND routing
- Assign IP addresses to interfaces like a router
- Create virtual interfaces for each VLAN, assign IP addresses to those interfaces
- inter-VLAN routing
 
**Switch Virtual Interfaces (SVIs)**
- Virtual interfaces assigned with IP addresses into a multilayer switch
- Configure each PC to use the SVI as their gateway
- Switch route the traffic to different VLAN
- VLAN must exist on the switch
- Switch must have at least one active (access/trunk) port in the VLAN

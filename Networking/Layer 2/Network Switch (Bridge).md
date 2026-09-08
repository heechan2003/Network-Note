---
type: concept
domain: networking
status: reviewed
aliases:
  - Switch
  - Bridge
---

# Network Switch (Bridge)
Link layer device, stores, filters and forwards frames
- Self Learning: learns which MAC addresses are reachable via ports / Switch table is filled
- Forwarding logic
    - Learn Sender's MAC & PORT
    - Lookup dest MAC in table
        - If found, forward to specific port
        - Not found, flood all except host sending frame to switch
- Cisco Console Port: USB or RJ45
    - Parity: None
    - Default Speed: 9600 bits per sec

|Frame Type|Switch Behavior|
|---|---|
|Unicast frame|Frame destined for a single target|
|Unknown Unicast frame|Frame that doesn't exist on MAC table, FLOOD|
 
## Network Interface
Defined boundary, a doorway between a device's internal OS and the external world of cables and radio waves

|Component|Description|
|---|---|
|Hardware|NIC (Network Interface Card)|
|Logical component|The interface has a MAC address for local-link delivery and one or more network-layer addresses such as IPv4 or IPv6. IP configuration is not inherently derived from the MAC address.|
 
## Switch Functions
| Switch Function | Description                                                                                                                                            |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Frame flooding  | Flood broadcasts and unknown unicasts to eligible ports in the VLAN, except the ingress port; multicast handling depends on snooping and configuration |
| Frame Filtering | Switch decides not to forward the frame                                                                                                                |
| Frame Switching | Standard, Switch finds dest MAC address and forwards                                                                                                   |
## Catalyst 9300
Modern, stackable Cisco enterprise switch family commonly used at access layer

### IOS XE
Network operating system on the switch
- CLI, Configuration System, Routing/Switching protocols, monitoring and automation
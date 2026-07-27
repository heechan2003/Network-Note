---
type: concept
domain: networking
status: imported
---

# Q-in-Q

802.1Q tunneling, a layer 2 VPN-style feature  
Lets provider carry customer's VLAN-tagged traffic across a provider switched network by adding a second VLAN tag

- Mainly used by service providers / Metro Ethernet providers (Only need one provider VLAN to carry traffic from customer site)

![[Attachments/Networking/Q-in-Q/Exported image 20260724140949-0.png|Cisco Q In Q Lab Vlan Tags]] ![[Attachments/Networking/Q-in-Q/Exported image 20260724140953-1.png|Ethernet Frame Q In Q]]  

C-tag: Customer VLAN tag  
S-tag / Metro tag: Service-provider VLAN tag
 
## Roles

Assymetric Link: One side is trunk, other side is tunnel-port

|   |   |
|---|---|
|Customer Edge / CE|Customer Device, connected as 802.1q trunk|
|Provider Edge / PE|Provider switch facing the customer|
|Provider / Core Switch|Switch inside the provider network|
|Tunnel Port|Provider edge port configured with switchport mode dot1q-tunnel|
 
## Frame Flow

1. Customer send frame tagged for VLAN 12
2. Provider edge switch receives it on Q-in-Q tunnel port
3. Provider edge switch adds outer VLAN 123
4. Provider core switches forward based on VLAN 123
5. Customer receives original VLAN 12
 
## Configuration

```text
show dot1q-tunel  
sw mode dot1q-tunnel: Defines outer provider VLAN  
l2protocol-tunnel [options]: l2protocol tunneling allow customer control-plane protocols to pass across provider network
```

```text
CDP
```

```text
STP
```

```text
VTP
```

```text
point-to-point: PAgP / LACP / UDLD, Recommended only on Point-to-point topologies
```
 
## Issues

### MTU Issue

Normal ethernet frame with 802.1Q add 4 bytes / Q-in-Q adds 4 bytes

- Provider switch support slightly larger frame 1504 bytes
 
### Native VLAN issue

Cisco recommends tagging native VLAN traffic in Q-in-Q design  
prevent native VLAN traffic from being sent to wrong destination when customer VLAN ID matches native VLAN

```text
vlan dot1q tag native
```

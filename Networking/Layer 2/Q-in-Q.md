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

|   |   |
|---|---|
|Customer Edge / CE|Customer device; the handoff may carry tagged customer VLANs|
|Provider Edge / PE|Provider switch facing the customer|
|Provider / Core Switch|Switch inside the provider network|
|Tunnel Port|Provider edge port configured with switchport mode dot1q-tunnel|
 
## Frame Flow

1. Customer sends a frame tagged for VLAN 12
2. Provider edge switch receives it on Q-in-Q tunnel port
3. Provider edge switch adds outer VLAN 123
4. Provider core switches forward based on VLAN 123
5. Customer receives original VLAN 12
 
## Configuration

```text
show dot1q-tunnel
interface GigabitEthernet1/0/1
 switchport access vlan 123
 switchport mode dot1q-tunnel
l2protocol-tunnel [cdp | stp | vtp | point-to-point]
```

The access VLAN is the outer service VLAN. `l2protocol-tunnel` can tunnel
selected customer Layer 2 control protocols; supported options and topology
restrictions vary by Cisco platform.
 
## Issues

### MTU Issue

Each 802.1Q tag adds 4 bytes. Adding an outer service tag to an already tagged
customer frame therefore increases its size by another 4 bytes.

- Every device along the provider path must accept the resulting frame size. A
  maximum-size 1518-byte untagged Ethernet frame becomes 1522 bytes with one
  tag and 1526 bytes with two tags, counting the FCS; platform MTU accounting
  may use different conventions.
 
### Native VLAN issue

Cisco recommends tagging native VLAN traffic in Q-in-Q design  
prevent native VLAN traffic from being sent to wrong destination when customer VLAN ID matches native VLAN

```text
vlan dot1q tag native
```

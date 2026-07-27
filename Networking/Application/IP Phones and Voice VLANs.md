---
type: concept
domain: networking
status: imported
aliases:
  - IP Phone
  - Voice over IP
  - VoIP
---

# IP Phones and Voice VLANs

VoIP (Voice over IP) enabling phone calls over IP network

- Connected to a switch like any other end host
- Cisco IP phone: Untagged data traffic from attached end-device -\> allows the traffic to pass trough unchanged without tagging
 
## Internal 3 port switch

Allows PC and IP phone to share a single switch port, traffic from the PC passes through the IP phone to the switch

1. Uplink to the external switch
2. downlink to the PC
3. internally to the phone itself
4. Separate Voice traffic (IP phone) from Data traffic (PC) via separate VLANs / Accomplished by voice VLAN, Data traffics are untagged, Voice traffic tagged with VLAN ID
 ![[Attachments/Networking/IP Phones and Voice VLANs/Exported image 20260724103343-0.png|VLAN 10 Data VLAN VLAN 11 Voice VLAN]]

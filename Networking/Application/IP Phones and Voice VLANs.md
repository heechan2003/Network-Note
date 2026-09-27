---
type: concept
domain: networking
status: reviewed
aliases:
  - IP Phone
  - Voice over IP
  - VoIP
---

# IP Phones and Voice VLANs
VoIP (Voice over IP) enabling phone calls over IP network
- Connected to a switch like any other end host
- On a common Cisco voice-VLAN access-port design, the phone tags its voice traffic while forwarding untagged traffic from the attached PC

Cisco IOS commands: [[Networking/Cisco IOS/Commands/VLAN (Cisco IOS)#Voice VLAN|Voice VLAN (Cisco IOS)]]

## Internal Three-Port Switch
Allows PC and IP phone to share a single switch port, traffic from the PC passes through the IP phone to the switch

1. Uplink to the external switch
2. downlink to the PC
3. internally to the phone itself
4. Separates phone voice traffic from PC data traffic using distinct VLANs;
   the common design leaves data untagged and tags voice traffic
 ![[Attachments/Networking/IP Phones and Voice VLANs/Exported image 20260724103343-0.png|VLAN 10 Data VLAN VLAN 11 Voice VLAN]]

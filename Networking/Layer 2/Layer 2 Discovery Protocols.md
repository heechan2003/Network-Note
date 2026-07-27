---
type: concept
domain: networking
status: imported
aliases:
  - CDP - LLDP
  - Layer 2 Discovery Protocol
---

# Layer 2 Discovery Protocols

Share information with and discover information about neighboring devices

- host name, IP address, device type, VLAN etc
- Often considered a security risk
 
## CDP (Cisco Discovery Protocol)

Cisco Proprietary Protocol

- CDP messages are periodically sent to multicast MAC address 0100.0CCC.CCCC
- Received CDP messages are proccessed and discarded / not forwared
- CDPv2 Messages sent every 60 seconds
- CDP holdtime: 180 seconds / discarded from CDP neighbor table
- Although CDP can report native VLAN mismatch, Not designed to pull VLAN database from neighbor (Role of VTP)
- Cisco made PD (Powered Devices) support CDP to be used in order to determine actual power requirement (e.g. provide power to access points connected to Cisco Switches)
 
## LLDP

Insdustry Standard Protocol (IEEE 802.1AB)

- LLDP messages are periodically sent to multicast MAC address 0180.C200.000E
- LLDP Messages sent every 30 seconds
- LLDP holdtime: 120 seconds
- Reinitialization delay: timer delay the actual initialization of LLDP / 2 seconds by default

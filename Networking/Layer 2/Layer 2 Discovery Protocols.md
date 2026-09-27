---
type: concept
domain: networking
status: reviewed
aliases:
  - CDP - LLDP
  - Layer 2 Discovery Protocol
---

# Layer 2 Discovery Protocols
Share information with and discover information about neighboring devices
- host name, IP address, device type, VLAN etc
- Often considered a security risk

Cisco IOS commands: [[Networking/Cisco IOS/Commands/CDP and LLDP (Cisco IOS)|CDP and LLDP (Cisco IOS)]]

## CDP (Cisco Discovery Protocol)
Cisco Proprietary Protocol
- CDP messages are periodically sent to multicast MAC address 0100.0CCC.CCCC
- Received CDP messages are processed locally and are not forwarded
- Common Cisco defaults are a 60-second advertisement interval and a 180-second hold time; verify the platform configuration
- Although CDP can report native VLAN mismatch, Not designed to pull VLAN database from neighbor (Role of VTP)
- Cisco devices can use CDP to exchange power requirements beyond basic physical-layer PoE classification
 
## LLDP
Industry-standard protocol (IEEE 802.1AB)
- LLDP messages are periodically sent to multicast MAC address 0180.C200.000E
- Common defaults are a 30-second advertisement interval and a 120-second hold time; verify the platform configuration
- The reinitialization delay prevents immediate LLDP restart after disablement; a common Cisco default is 2 seconds

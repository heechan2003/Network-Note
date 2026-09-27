---
type: concept
domain: cybersecurity
status: reviewed
aliases:
  - Dynamic ARP Inspection
  - DAI
---

# Dynamic ARP Inspection (DAI)
Filter [[Networking/Layer 2/Address Resolution Protocol (ARP)|ARP]] messages received on untrusted ports.
- Enabled VLANs generally begin with interfaces untrusted
- Keep end-host-facing ports untrusted. Trust only controlled infrastructure paths, such as an uplink toward a legitimate router, after validating the topology; a trusted port bypasses normal DAI checks

Cisco IOS commands: [[Networking/Cisco IOS/Commands/DAI (Cisco IOS)|DAI (Cisco IOS)]]

## Attacks
### ARP Poisoning (Man-in-the-Middle)
Similar to DHCP poisoning, Involves manipulating target's ARP tables so traffic is sent to the attacker.
- An attacker can send forged ARP requests or replies claiming another device's IP-to-MAC mapping
- Hosts may update neighbor caches from unsolicited or gratuitous ARP depending on operating-system behavior and state; success does not require the forged reply to arrive last

## Operation
- Inspect Sender MAC and sender IP fields of ARP messages received on untrusted ports
- Commonly checks sender bindings against the [[Cybersecurity/Defensive Controls/DHCP Snooping|DHCP snooping]] table; validation options can also check Ethernet/ARP address consistency
- ARP ACLs can be manually configured to map IP addresses/MAC addresses for DAI to check / Hosts that don't use DHCP
- Supports rate limiting, which must be tuned to avoid error-disabling a port during legitimate bursts; [[Networking/Cisco IOS/Commands/Errdisable Recovery (Cisco IOS)|errdisable recovery]] can re-enable the port

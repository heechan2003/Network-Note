---
type: concept
domain: cybersecurity
status: imported
aliases:
  - Spoofing
---

# Spoofing Attacks

Spoof address: Fake Source Address (IP or MAC address).

## DHCP Exhaustion

Attacker uses spoofed MAC address to flood DHCP discover messages.
Target server's DHCP pool becomes full, resulting in DoS to other devices.

![[Attachments/Cybersecurity/Spoofing Attacks/Exported image 20260724141206-0.png|DHCP POOL DHCP Discover FULL Src AA.BB.CC.11.22.33...]]

## DNS Spoofing and Poisoning

Attacker palnt bogus addresses, thus diverting a user request to malicious servers.
Intercepts and changes the DNS response message to redirect users to a malicious website or IP address.

![[Attachments/Cybersecurity/Spoofing Attacks/Exported image 20260724141207-1.png|Client DNS server Real website 1. Request to real ...]]

## Switch Poisoning

Attacker fills up switching table with bogus MAC addresses forcing switch to broadcast all incoming data frame to all outgoing ports.

- Attacker has control of a device attached to one of the port
- Mitigated by MAC address authentication

## VLAN Hopping

Attack allowing an attacking host on a VLAN to gain access to resources on other VLANs that would normally be restricted.

- Switch spoofing: Attacker impersonates a trunking switch responding to tagging and trunking protocols
- Double tagging: Sending frame to more than one VLAN by inserting two VLAN tags to frame it transmits

## Related Notes

- [[Cybersecurity/Defensive Controls/Switch Port Security|Switch port security]]
- [[Cybersecurity/Defensive Controls/DHCP Snooping|DHCP snooping]]
- [[Networking/Layer 2/Virtual LAN (VLAN)|Virtual LAN (VLAN)]]
- [[Networking/Application/Domain Name System (DNS)|Domain Name System (DNS)]]

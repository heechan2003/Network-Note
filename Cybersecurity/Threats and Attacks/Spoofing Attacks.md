---
type: concept
domain: cybersecurity
status: imported
aliases:
  - Spoofing
---

# Spoofing Attacks

Spoofing falsifies an address, name, identifier, or other claimed origin.

## DHCP Exhaustion

An attacker sends many DHCP discovery/request flows, commonly with changing
client identifiers or MAC addresses.
Target server's DHCP pool becomes full, resulting in DoS to other devices.

![[Attachments/Cybersecurity/Spoofing Attacks/Exported image 20260724141206-0.png|DHCP POOL DHCP Discover FULL Src AA.BB.CC.11.22.33...]]

## DNS Spoofing and Poisoning

An attacker causes a resolver or client to accept a false DNS mapping, for
example through cache poisoning, compromised configuration, or an accepted
forged response. Interception is one method, not a required step.

![[Attachments/Cybersecurity/Spoofing Attacks/Exported image 20260724141207-1.png|Client DNS server Real website 1. Request to real ...]]

## Switch Poisoning

MAC flooding attempts to exhaust a switch's forwarding-table capacity with
bogus source addresses. Affected switches may flood unknown-unicast traffic
within the VLAN, rate-limit learning, drop entries, or protect table resources;
behavior is platform-specific and does not mean every frame is broadcast.

- Attacker has control of a device attached to one of the port
- Mitigations include port security, 802.1X, learning/rate limits, segmentation,
  and monitoring; MAC addresses alone are not strong authentication

## VLAN Hopping

Attack allowing an attacking host on a VLAN to gain access to resources on other VLANs that would normally be restricted.

- Switch spoofing: Attacker impersonates a trunking switch responding to tagging and trunking protocols
- Double tagging: Under specific native-VLAN and trunk conditions, an
  attacker-supplied outer tag is removed on one trunk and an inner tag is
  interpreted on the next. It is generally one-way and does not grant arbitrary
  bidirectional access to every VLAN

## Related Notes

- [[Cybersecurity/Defensive Controls/Switch Port Security|Switch port security]]
- [[Cybersecurity/Defensive Controls/DHCP Snooping|DHCP snooping]]
- [[Networking/Layer 2/Virtual LAN (VLAN)|Virtual LAN (VLAN)]]
- [[Networking/Application/Domain Name System (DNS)|Domain Name System (DNS)]]

---
type: concept
domain: cybersecurity
status: reviewed
aliases:
  - Spoofing
---

# Spoofing Attacks
Spoofing falsifies an address, name, identifier, or other claimed origin.

## IP Address Spoofing
An attacker forges the source IP address of packets
- hide its identity / impersonate a trusted host / direct replies at a victim.
- [[Unicast Reverse Path Forwarding (uRPF)|uRPF]]: drops ingress packets that fail source address routing-table check

## DHCP Exhaustion
An attacker sends many DHCP discovery/request flows, commonly with changing
client identifiers or MAC addresses.
Target server's DHCP pool becomes full, resulting in DoS to other devices.
- [[Cybersecurity/Defensive Controls/DHCP Snooping|DHCP snooping]] rate limits and binding checks on untrusted ports reduce exposure

![[Attachments/Cybersecurity/Spoofing Attacks/Exported image 20260724141206-0.png|DHCP POOL DHCP Discover FULL Src AA.BB.CC.11.22.33...]]

## DNS Spoofing and Poisoning
An attacker causes a resolver or client to accept a false [[Networking/Application/Domain Name System (DNS)|DNS]] mapping, for
example through cache poisoning, compromised configuration, or an accepted
forged response. Interception is one method, not a required step.

![[Attachments/Cybersecurity/Spoofing Attacks/Exported image 20260724141207-1.png|Client DNS server Real website 1. Request to real ...]]

## Switch Poisoning
MAC flooding attempts to exhaust a switch's forwarding-table capacity with
bogus source addresses. Affected switches may flood unknown-unicast traffic
within the VLAN, rate-limit learning, drop entries, or protect table resources;
behavior is platform-specific and does not mean every frame is broadcast.
- Attacker has control of a device attached to one of the port
- Mitigations include [[Cybersecurity/Defensive Controls/Switch Port Security|port security]], [[Cybersecurity/Identity and Access/IEEE 802.1X Port-Based Network Access Control|802.1X]], learning/rate limits, segmentation, and monitoring; MAC addresses alone are not strong authentication

## VLAN Hopping
Attack allowing an attacking host on a [[Networking/Layer 2/Virtual LAN (VLAN)|VLAN]] to gain access to resources on other VLANs that would normally be restricted.
- Switch spoofing: Attacker impersonates a trunking switch responding to tagging and trunking protocols such as [[Networking/Layer 2/Dynamic Trunking Protocol (DTP)|DTP]]
- Double tagging: Under specific native-VLAN and trunk conditions, an attacker-supplied outer tag is removed on one trunk and an inner tag is interpreted on the next. It is generally one-way and does not grant arbitrary bidirectional access to every VLAN

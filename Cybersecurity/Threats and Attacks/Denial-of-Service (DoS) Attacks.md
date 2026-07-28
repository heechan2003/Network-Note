---
type: concept
domain: cybersecurity
status: imported
aliases:
  - Denial-of-Service
  - DoS
---

# Denial-of-Service (DoS) Attacks

Threaten the availability of a system.

## TCP SYN Flood

1. TCP three-way handshake: SYN | SYNACK | ~~ACK~~
2. The attacker sends countless TCP SYN msg to the target.
3. The target sends a SYN-ACK msg in response to each SYN received.
4. Attacker never replies with the final ACK of the TCP three-way handshake.
5. Incomplete connections fill up target's TCP connection table.
6. Attacker continues sending SYN msg.
7. Target no longer able to make legitimate TCP connection.

![[Attachments/Cybersecurity/Denial-of-Service (DoS) Attacks/Exported image 20260724141139-0.png|SYN SYNACK SYN SYNACK SYN Attacker SYNACK Target I...]]

## DNS DDoS

Attacker uses multiple compromised devices / Botnet to send a high volume of DNS requests to a DNS server, overwhelming its capacity.

![[Attachments/Cybersecurity/Denial-of-Service (DoS) Attacks/Exported image 20260724141140-1.png|Attacker Bot Legitimate Bot User DMS Resolver Bot]]

## Broadcast Storms

Prevented by STP.

![[Attachments/Cybersecurity/Denial-of-Service (DoS) Attacks/Exported image 20260724141142-2.png|ARP Request 10.0.0.024 Dst FFFF.FFFF.FFFF SW1 SW2 ...]]

### MAC Address Flapping

Frame arriving on switchport the switch uses the source MAC address field to learn the MAC addres and update the table. Switch continuously updates the interface in its MAC address table.

## Related Notes

- [[Cybersecurity/Threats and Attacks/Reflection and Amplification Attacks|Reflection and amplification attacks]]
- [[Networking/Transport/Transmission Control Protocol (TCP)|Transmission Control Protocol (TCP)]]
- [[Networking/Application/Domain Name System (DNS)|Domain Name System (DNS)]]
- [[Networking/Layer 2/Spanning Tree Protocol (STP)|Spanning Tree Protocol (STP)]]

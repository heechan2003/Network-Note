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
2. The attacker sends a high rate of TCP SYN segments to the target.
3. The target allocates or encodes half-open-connection state and normally
   returns SYN-ACK segments.
4. Attacker never replies with the final ACK of the TCP three-way handshake.
5. Incomplete connections fill up target's TCP connection table.
6. The attacker continues sending SYN segments.
7. If state, CPU, bandwidth, or another limit is exhausted, legitimate
   connections are delayed or rejected.

SYN cookies, backlog tuning, rate controls, upstream filtering, and load
distribution can reduce impact; modern stacks do not all retain identical
state for every SYN.

![[Attachments/Cybersecurity/Denial-of-Service (DoS) Attacks/Exported image 20260724141139-0.png|SYN SYNACK SYN SYNACK SYN Attacker SYNACK Target I...]]

## DNS DDoS

Attacker uses multiple compromised devices / Botnet to send a high volume of DNS requests to a DNS server, overwhelming its capacity.

![[Attachments/Cybersecurity/Denial-of-Service (DoS) Attacks/Exported image 20260724141140-1.png|Attacker Bot Legitimate Bot User DMS Resolver Bot]]

## Broadcast Storms

Layer 2 loops, faults, or excessive broadcast generation can create a broadcast
storm. STP reduces storms caused by redundant switching loops when correctly
operating, but it does not prevent every storm. Loop protection, storm control,
segmentation, and root-cause remediation provide additional safeguards.

![[Attachments/Cybersecurity/Denial-of-Service (DoS) Attacks/Exported image 20260724141142-2.png|ARP Request 10.0.0.024 Dst FFFF.FFFF.FFFF SW1 SW2 ...]]

### MAC Address Flapping

When frames with the same source MAC arrive on different ports, a switch
repeatedly moves that MAC-table entry. This can indicate a loop, duplicate MAC,
virtual-machine movement, link aggregation fault, or deliberate spoofing.

## Related Notes

- [[Cybersecurity/Threats and Attacks/Reflection and Amplification Attacks|Reflection and amplification attacks]]
- [[Networking/Transport/Transmission Control Protocol (TCP)|Transmission Control Protocol (TCP)]]
- [[Networking/Application/Domain Name System (DNS)|Domain Name System (DNS)]]
- [[Networking/Layer 2/Spanning Tree Protocol (STP)|Spanning Tree Protocol (STP)]]

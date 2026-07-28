---
type: concept
domain: cybersecurity
status: imported
aliases:
  - Man-in-the-Middle Attack
  - MitM
---

# Man-in-the-Middle (MitM) Attacks

Attacker between the source and dest to eavesdrop on communications, or to modify the traffic before it reaches dest.

## ARP Spoofing and Poisoning

- Compromises Confidentiality and Integrity
- Mitigated by per port address limit, trusted binding table for verification
- Host sends ARP request, asks for MAC address of another device
- Target sends an ARP reply, informing the requester of its MAC address
- Attacker waits and sends another ARP reply after the legitimate replier
- Attacker ARP reply arrives last, overwrite the legitimate ARP entry in PC1's ARP table
- PC1's traffic to SRV1 is forwarded to Attacker
- Attacker can also modify the traffic before forwarding to SRV1

![[Attachments/Cybersecurity/Man-in-the-Middle (MitM) Attacks/Exported image 20260724141156-0.png|ARP request Who is 10.0.0.1? 10.0.0.10 10.0.0.1 AR...]]

## DNS Hijacking

PiTM attack, attacker changes User's DNS setting pointing to a fake DNS resolver. Attacker can then direct users to a different website or IP address.

![[Attachments/Cybersecurity/Man-in-the-Middle (MitM) Attacks/Exported image 20260724141157-1.png|Step 2 Forward the traffic to the malicious server...]]

## Related Notes

- [[Networking/Layer 2/Address Resolution Protocol (ARP)|Address Resolution Protocol (ARP)]]
- [[Cybersecurity/Defensive Controls/Dynamic ARP Inspection (DAI)|Dynamic ARP Inspection (DAI)]]
- [[Cybersecurity/Defensive Controls/DHCP Snooping|DHCP Snooping]]

---
type: concept
domain: cybersecurity
status: imported
aliases:
  - Man-in-the-Middle Attack
  - MitM
---

# Man-in-the-Middle (MitM) Attacks

An active intermediary positions itself on, or redirects, a communication path
to observe, relay, suppress, replay, or modify traffic. End-to-end authenticated
encryption can prevent useful reading or modification even when the path is
controlled.

## ARP Spoofing and Poisoning

- Compromises Confidentiality and Integrity
- Mitigations can include DAI with valid bindings, static mappings for suitable
  infrastructure, segmentation, endpoint detection, and authenticated
  encryption. Port-security MAC limits alone do not validate IP-to-MAC claims.
- Host sends ARP request, asks for MAC address of another device
- Target sends an ARP reply, informing the requester of its MAC address
- The attacker sends forged ARP claims. Whether a host updates its cache
  depends on its neighbor-cache state and operating-system policy; the forged
  reply does not simply have to arrive last
- PC1's traffic to SRV1 is forwarded to Attacker
- Attacker can also modify the traffic before forwarding to SRV1

![[Attachments/Cybersecurity/Man-in-the-Middle (MitM) Attacks/Exported image 20260724141156-0.png|ARP request Who is 10.0.0.1? 10.0.0.10 10.0.0.1 AR...]]

## DNS Hijacking

An attacker changes resolver configuration, compromises a resolver or
authoritative path, or forges an accepted response so a name resolves to an
attacker-chosen destination. DNS hijacking can enable interception but is not
always itself an on-path attack. TLS certificate validation and DNSSEC, where
correctly deployed for the relevant data, constrain different parts of this
risk.

![[Attachments/Cybersecurity/Man-in-the-Middle (MitM) Attacks/Exported image 20260724141157-1.png|Step 2 Forward the traffic to the malicious server...]]

## Related Notes

- [[Networking/Layer 2/Address Resolution Protocol (ARP)|Address Resolution Protocol (ARP)]]
- [[Cybersecurity/Defensive Controls/Dynamic ARP Inspection (DAI)|Dynamic ARP Inspection (DAI)]]
- [[Cybersecurity/Defensive Controls/DHCP Snooping|DHCP Snooping]]

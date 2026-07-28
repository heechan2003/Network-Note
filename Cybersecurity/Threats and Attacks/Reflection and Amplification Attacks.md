---
type: concept
domain: cybersecurity
status: reviewed
aliases:
  - Reflection
---

# Reflection and Amplification Attacks

An attacker sends requests to third-party reflectors while spoofing the
victim's source address. This normally relies on a connectionless protocol and
networks that permit source-address spoofing. The reflector sends replies to
the victim.

- Large amount of traffic leads to DoS

![[Attachments/Cybersecurity/Reflection and Amplification Attacks/Exported image 20260724141152-0.png|5.6.7.8 X httpswww.cloudflare.comlearningddosdnsam...]]

## Amplification

Amount of traffic sent by the attacker is small, but triggers large amount of traffic to be sent from the reflector to the target.

## DNS Amplification and Reflection

DDoS

1. Attacker sends a DNS query with spoofed source IP address to a DNS server.
2. A recursive resolver or authoritative server sends its response to the
   spoofed victim; selected query types or DNSSEC data can make the response
   much larger than the request.
3. Many reflectors and requests create a flood toward the victim.

Source-address validation, closing open recursive resolvers, response-rate
limiting where appropriate, and upstream DDoS controls reduce the risk.

## Related Notes

- [[Cybersecurity/Threats and Attacks/Denial-of-Service (DoS) Attacks|Denial-of-Service attacks]]
- [[Networking/Application/Domain Name System (DNS)|Domain Name System (DNS)]]

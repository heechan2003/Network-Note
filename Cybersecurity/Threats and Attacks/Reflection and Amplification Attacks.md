---
type: concept
domain: cybersecurity
status: imported
aliases:
  - Reflection
---

# Reflection and Amplification Attacks

Attacker sends traffic to a reflector, spoofs the source address of its packets using the target's IP address.
Reflector (ie. DNS server) sends the reply to target's IP address.

- Large amount of traffic leads to DoS

![[Attachments/Cybersecurity/Reflection and Amplification Attacks/Exported image 20260724141152-0.png|5.6.7.8 X httpswww.cloudflare.comlearningddosdnsam...]]

## Amplification

Amount of traffic sent by the attacker is small, but triggers large amount of traffic to be sent from the reflector to the target.

## DNS Amplification and Reflection

DDoS

1. Attacker sends a DNS query with spoofed source IP address to a DNS server.
2. DNS server responds with a much larger packet size than original query.
3. Results in a flood of traffic of the victim's system, overwhelming it.

## Related Notes

- [[Cybersecurity/Threats and Attacks/Denial-of-Service (DoS) Attacks|Denial-of-Service attacks]]
- [[Networking/Application/Domain Name System (DNS)|Domain Name System (DNS)]]

---
type: concept
domain: cybersecurity
status: reviewed
aliases:
  - Tunneling
  - DNS Tunneling / Exfiltration
---

# DNS Tunneling

Networks often permit DNS to approved resolvers, which can give DNS traffic a
path across security boundaries. Well-designed policy does not allow arbitrary
DNS to every destination.

DNS tunneling encodes another data stream in DNS names, types, or responses.
Attackers can use it for command-and-control or exfiltration, while authorized
tools can use similar techniques for testing. Detection should combine resolver
policy, query/response features, volume, domain reputation, and endpoint
context; unusual DNS alone is not proof of compromise.

![[Attachments/Cybersecurity/DNS Tunneling/Exported image 20260724141149-0.png|Organizations Intranet Internet Local DNS Resolver...]]

## Related Notes

- [[Networking/Application/Domain Name System (DNS)|Domain Name System (DNS)]]
- [[Cybersecurity/Defensive Controls/Firewalls|Firewalls]]

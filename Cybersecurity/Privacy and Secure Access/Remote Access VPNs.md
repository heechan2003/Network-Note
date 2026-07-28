---
type: concept
domain: cybersecurity
status: reviewed
aliases:
  - Remote-Access VPNs
---

# Remote Access VPNs

Remote-access VPNs authenticate a user/device and create a protected path from
an endpoint to a VPN gateway over an untrusted network.

- Common designs use TLS-based VPN protocols, IPsec/IKEv2, WireGuard, or
  vendor-specific protocols
- Access can use an installed client or, for limited applications, a
  browser-based gateway
- The gateway can be a firewall, concentrator, router, or cloud service
- Allows end users to securely access resources on the company's internal network without being directly connected to the company network

A VPN protects traffic on the tunnel but does not make an unmanaged or
compromised endpoint trustworthy. Use least-privilege authorization,
phishing-resistant MFA where appropriate, endpoint posture, logging, DNS/route
policy, and current cryptographic configuration.

![[Attachments/Cybersecurity/Remote Access VPNs/Exported image 20260724140904-0.png|Employees home PC TLS VPN Tunnel Data Center Emplo...]]

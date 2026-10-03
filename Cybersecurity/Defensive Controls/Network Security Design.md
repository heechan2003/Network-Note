---
type: concept
domain: cybersecurity
status: draft
---

# Network Security Design
 Secure design layers components / No single product stops every threat
- Cisco SAFE: Cisco's security framework that designs security per place in the network (branch, campus, data center, edge, cloud, WAN)

## Threat Defense
Components chosen to cover all three phases of attack
- Before, During and After attack
- Talos threat intelligence: Cisco's threat research team that supplies reputation and signature data

### Components

| Function                  | Cisco Component                                | Role                                                                                                       |
| ------------------------- | ---------------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| DNS-layer security        | Umbrella                                       | Cloud DNS service that blocks requests to malicious domains before any connection is made                  |
| Content security          | Secure Web Appliance (WSA), Secure Email (ESA) | Web and email gateways that filter URLs, spam, and phishing and scan downloads and attachments for malware |
| Firewall and IPS          | Secure Firewall                                | NGFW combining stateful filtering, application awareness and inline IPS (Secure IPS) / IDS only alerts     |
| Network behavior analysis | Secure Network Analytics (Stealthwatch)        | Analyzes NetFlow telemetry to detect threats already inside the network                                    |
| Identity and policy       | Identity Services Engine (ISE)                 | Identifies who and what is connected (device posture, assigns access policy, security groups)              |

## Endpoint Security
Endpoints (laptops, phones, IoT, personal devices)
- Point-in-time antivirus cannot keep up with constantly changing malware variants

### Secure Endpoint
Malware protection on the endpoint across the attack continuum
- Before: Talos intelligence blocks known threats
- During: File reputation lookups and sandboxing (Secure Malware Analytics) judge files as they arrive
- After: Retrospection keeps tracking files that were allowed (file later found malicious is flagged and removed wherever it spread)
- Same malware protection engine also runs in email gateway, web gateway, and firewall

### Secure Client
Modular endpoint agent
- VPN client using TLS or IPsec IKEv2
- Posture check: Verifies antivirus and firewall compliance / ISE restricts network access until the endpoint complies
- Roaming protection: Keeps Umbrella DNS protection active when the device is off the corporate network
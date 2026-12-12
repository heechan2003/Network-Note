---
type: concept
domain: cybersecurity
status: draft
---

# Network Security Design
 Secure design layers components / No single product stops every threat
- Cisco SAFE: Cisco's security framework that designs security per PIN (place in the network / e.g. branch, campus, data center, edge, cloud, WAN)

## Threat Defense
Components chosen to cover all three phases of attack
- Talos threat intelligence: Cisco's threat research team that supplies reputation and signature data

| Phase  | Goal                                              | Example Components                                       |
| ------ | ------------------------------------------------- | -------------------------------------------------------- |
| Before | Know assets and enforce policy to prevent attacks | Secure Firewall policy, ISE, Umbrella                    |
| During | Detect and block attacks in progress              | Secure IPS, malware protection in the gateways           |
| After  | Scope, contain, and remediate breaches            | Secure Network Analytics, retrospective malware analysis |

### Components

| Function                  | Cisco Component                                    | Role                                                                                                       |
| ------------------------- | -------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| DNS-layer security        | Cisco Umbrella                                     | Cloud DNS service that blocks requests to malicious domains before any connection is made                  |
| Content security          | Secure Web Appliance (WSA), Secure Email (ESA)     | Web and email gateways that filter URLs, spam, and phishing and scan downloads and attachments for malware |
| Firewall and IPS          | Secure Firewall                                    | NGFW combining stateful filtering, application awareness and inline IPS (Secure IPS) / IDS only alerts     |
| Network behavior analysis | Secure Network Analytics (Stealthwatch Enterprise) | On-premises appliances that analyze flow telemetry to detect threats already inside the network            |
|                           | Secure Cloud Analytics (Stealthwatch Cloud)        | SaaS flow analysis covering public cloud and on-premises networks                                          |
| Identity and policy       | Identity Services Engine (ISE)                     | Identifies who and what is connected (device posture, assigns access policy, security groups)              |

## Endpoint Security
Endpoints (laptops, phones, IoT, personal devices)
- Point-in-time antivirus cannot keep up with constantly changing malware variants

### Secure Endpoint
Cisco's EDR (endpoint detection and response) / malware protection that applies the Before/During/After phases on the endpoint
- Detection combines Talos threat intelligence with machine-learning behavior analysis / response contains threats by quarantining files and isolating the infected endpoint from the network
- Before: Talos intelligence blocks known threats
- During: File reputation lookups and sandboxing (Secure Malware Analytics) judge files as they arrive
- After: Retrospection keeps tracking files that were allowed (file later found malicious is flagged and removed wherever it spread)
- Same malware protection engine also runs in email gateway, web gateway, and firewall

### Secure Malware Analytics
Sandbox for suspicious files (formerly Threat Grid)
- Static analysis inspects the file without running it
- Dynamic analysis runs it in a sandbox and observes its behavior
- Results are combined with Talos intelligence to decide whether the file is malware
- Supplies the sandboxing verdict that Secure Endpoint uses in the During phase

### Secure Client
Modular endpoint agent
- VPN client using TLS or IPsec IKEv2
- Posture check: Verifies antivirus and firewall compliance / ISE restricts network access until the endpoint complies
- Roaming protection: Keeps Umbrella DNS protection active when the device is off the corporate network
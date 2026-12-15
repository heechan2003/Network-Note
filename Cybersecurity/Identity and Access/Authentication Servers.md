---
type: concept
domain: cybersecurity
status: reviewed
aliases:
  - Authentication Server
sources:
  - https://www.rfc-editor.org/rfc/rfc4120
  - https://www.rfc-editor.org/rfc/rfc4556
  - https://www.rfc-editor.org/rfc/rfc2865
  - https://www.rfc-editor.org/rfc/rfc8907
commands:
  - "[[Networking/Cisco IOS/Commands/AAA (Cisco IOS)|AAA (Cisco IOS)]]"
---

# Authentication Servers
An authentication server verifies credentials or cryptographic evidence and
returns an authentication result or credential

## Kerberos
Kerberos V5 is a centralized network authentication and key-distribution
protocol
- Key Distribution Center (KDC) exposes an Authentication Service (AS) and Ticket-Granting Service (TGS).
- The AS authenticates a client and issues a Ticket-Granting Ticket (TGT)
- The client presents the TGT to the TGS to obtain service tickets
- Core Kerberos V5 ticket protection uses symmetric cryptography, but PKINIT adds public-key cryptography for initial authentication
- Kerberos V4 is obsolete
 
### Kerberos Realms
A realm is an administrative authentication domain identified by a realm name
- KDC databases can be replicated for availability
- write topology, database protection, and key-management practices depend on the implementation
- KDC compromise is high impact because the KDC holds long-term key material
![[Attachments/Cybersecurity/Authentication Servers/Exported image 20260724141241-0.png|A Kerberos environment consists of A Kerberos serv...]]

### Kerberos 4
Basic third-party authentication scheme
![[Attachments/Cybersecurity/Authentication Servers/Exported image 20260724141242-1.png|Client C Authentication Server AS TGS Server B Cli...]]

## AAA Server
Enterprises use AAA servers to centralize authentication, authorization, and
accounting
 
### AAA Service
Framework for controlling and monitoring access to systems and networks
- Authentication: Process of verifying a user's identity
- Authorization: Process of granting appropriate access and permissions
- Accounting: Process of recording the user's activities on the system
 
### RADIUS
RADIUS is an IETF protocol commonly used for network-access AAA RADIUS/UDP
- uses UDP 1812 for authentication/authorization and UDP 1813 for accounting
- Authentication and authorization attributes commonly share one exchange
- Classic RADIUS protects selected password attributes but does not encrypt the whole packet; its legacy shared-secret construction does not provide modern transport security
- Use a protected management network or a secured transport such as RADIUS/TLS where supported
 
1. The network access server acts as a RADIUS client and sends Access-Request messages
2. The RADIUS server can reply with Access-Accept, Access-Reject, or Access-Challenge and associated policy attributes
 
### TACACS+
TACACS+ originated at Cisco and is documented in RFC 8907
- normally uses TCP port 49
- It supports separate authentication, authorization, and accounting exchanges
- The packet body is obfuscated/encrypted while the header remains visible, but RFC 8907's legacy construction does not provide modern authenticated encryption

### Cisco Identity Services Engine (ISE)
Cisco's AAA and network access control (NAC) server
- Runs as a separate appliance or VM
- Acts as the RADIUS server for network access (802.1X, MAB) and the TACACS+ server for device administration
- Authorization results can assign VLAN, downloadable ACL, or TrustSec SGT
- Posture: restricts network access until the endpoint meets compliance policy
- Profiling: identifies the endpoint's device type from network data (DHCP, CDP/LLDP, RADIUS) / profile selects the authorization policy

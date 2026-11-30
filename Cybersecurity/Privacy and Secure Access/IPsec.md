---
type: concept
domain: cybersecurity
status: reviewed
aliases:
  - IPSec
  - IPsec Site-to-Site VPNs
  - IPSec (Site-to-Site)
sources:
  - https://www.rfc-editor.org/rfc/rfc4301
  - https://www.rfc-editor.org/rfc/rfc4303
  - https://www.rfc-editor.org/rfc/rfc7296
  - https://www.rfc-editor.org/rfc/rfc3948
commands:
  - "[[Networking/Cisco IOS/Commands/IPsec (Cisco IOS)|IPsec (Cisco IOS)]]"
---

# IPsec
A site-to-site IPsec VPN applies IP-layer security policy between gateways or hosts
- often to connect networks across an untrusted provider
- Basic policy-based site-to-site configurations commonly protect selected unicast traffic
- Multicast, broadcast-like discovery, and dynamic routing depend on the VPN interface/overlay and platform
![[Attachments/Cybersecurity/IPsec/Exported image 20260724140910-1.png|Formats Transport mode Transport mode with AH with...]]

## SA (Security Association)
SA is a one-way set of security parameters used to process protected traffic
- Bidirectional communication normally uses at least two IPsec SAs
- Endpoints maintain algorithms, keys, sequence state, lifetimes, selectors, and related parameters
- Calling IPsec “connection-oriented” is misleading: IP remains connectionless, while the implementation maintains SA state
![[Attachments/Cybersecurity/IPsec/Exported image 20260724140908-0.png|headquarters Internet branch office 200.168.1.100 ...]]

### SAD (Security Association Database)
Each endpoint stores active SA state in its SAD
- Outbound processing selects an SA according to security policy
- Inbound processing uses the SPI together with destination/protocol context to find the SA and validate/process the packet
 
**SAD Entry Parameters**
- Sequence number counter
- IPsec mode
    - AH Information
    - ESP Information
- Lifetime of the SA

## Internet Key Exchange (IKE)
Protocol that negotiates SAs between peers
- UDP 500

### IKEv1
**IKE SA (Phase 1)**
Internet Security Association and Key Management Protocol (ISAKMP) SA
authenticate the peers once and build a protected control channel for negotiating, rekeying, and deleting IPsec SAs / carries no user data
![[IPsec-img-20260925-211333.png]]
- Main Mode: 6 messages, 3 round trips
- Aggressive Mode: 3 messages, 1 round trip

Steps
1. Negotiation
	1. initiator sends all its ISAKMP policies
	2. responder accepts first matching policy in priority order (lowest number first / encryption, hash, authentication, DH group (key size) must match exactly
	3. no match: Phase 1 fails
2. DH Key Exchange
3. Authentication (Pre-shared Key or Certificate)

**IPsec SA (Phase 2)**
encrypt user traffic with short-lived keys that are rekeyed cheaply over the IKE SA
- one SA per direction per protected flow
![[IPsec-img-20260925-211413.png]]
Peers negotiate
- IPSec protocol (AH / ESP)
- Encapsulation Mode (Transport / Tunnel)
- Encryption (DES / 3DES / AES)
- Integrity (HMAC-MD5 / HMAC-SHA): per-packet tamper check
- Lifetime: expiration
- Perfect Forward Secrecy (PFS): optional extra Diffie-Hellman exchange
	- Each session key is derived independently and a compromised key does not expose later keys / recommended but costs extra CPU

Cisco IOS XE 17.11.1a and later: rejects DES, 3DES, MD5, DH groups 1, 2, and 5, esp-gmac transforms by default / use AES, SHA-2, and DH group 14 or higher

Quick Mode: 3 messages, protected by the IKE SA
- IKEv2 calls these Child SAs

### IKEv2
Replaces IKEv1's modes with fixed 4-message initial exchange that builds the IKE SA and first Child SA (IPsec SA) together
- IKE_SA_INIT (2 messages): negotiates algorithms and performs DH exchange
- IKE_AUTH (2 messages): authenticates peers and creates the first Child SA
- CREATE_CHILD_SA (2 messages): separate optional exchange that adds further Child SAs or rekeys

## Encapsulating Security Payload (ESP)
Provide confidentiality plus integrity/data-origin authentication and anti-replay
- RFC4303
- Common choice for IPSec Protocol
- Modern suites commonly use AEAD / Exact services depend on the SA
- IP protocol 50

**ESP Encapsulation**
- ESP Trailer
	- Padding for block ciphers
	- Next header points to original IP header
- ESP Header
	- SPI (Security Parameter Index), ID for SA
	- Sequence Number to thwart replay attacks
- ESP Auth: data is produced by the negotiated integrity or AEAD algorithm
	- Outer IP header not covered by ESP integrity protection
 
### ESP Transport Mode
Inserts ESP Header, Trailer, Auth after IP header
![[IPsec-img-20260925-220049.png]]

### ESP Tunneling Mode
Complete original IP packet is encapsulated as the protected inner packet
- New IP header added by Firewall/Routers
- End hosts or security gateways can be IPsec endpoints

![[Attachments/Cybersecurity/IPsec/Exported image 20260724140913-3.png|enchilada authenticated encrypted new IP ESP origi...]]
**ESP tunnel-mode outbound processing**
1. Add any required padding, pad length, and next-header value in the ESP trailer
2. Encrypt the protected payload and trailer when confidentiality is enabled
3. Prepend the ESP header containing the SPI and sequence number
4. Generate an integrity tag over the fields specified by the selected algorithm
5. Prepend new IP header
 
## Authentication Header (AH)
Provides integrity, data-origin authentication, and anti-replay without confidentiality
- RFC4302
- Doesn't offer encryption / AH also authenticates immutable IP-header fields and is incompatible with ordinary NAT changes
- IP protocol 51

**AH Header**
- Next Header: Identifies next protocol
- Length
- SPI (Security Parameter Index): 32-bit identifier for flow
- Sequence: Sequence number protection against replay attacks
- ICV (Integrity Check Value): Calculated hash of the entire packet for integrity

### AH Transport Mode
Adds AH header after IP header
![[IPsec-img-20260925-215553.png]]

### AH Tunnel Mode
New IP header added on top of original IP packet
- Useful with private IP addresses
![[IPsec-img-20260925-215602.png]]

## Policy-Based IPsec (Crypto Map)
Crypto ACL decides what is protected / crypto map applied to the outbound physical interface
- Only protects unicast traffic its ACL matches: can't carry a routing protocol's multicast hellos or non-IP payloads
- SA is built on demand when matching traffic appears
- Not recommended for tunnel protection
	- Crypto maps can't natively support MPLS
	- Crypto map configs grow complex (often misconfigured)
	- Crypto ACL entries can consume excessive TCAM

## Route-Based IPsec (IPsec Profile)
Routing decides what is protected: whatever the routing table sends into the tunnel interface is protected
- IPsec profile applied to the tunnel interface
- Tunnel interface is a routable logical link: dynamic routing protocols and multicast run over it and can form and hold adjacencies, independent of user traffic

### GRE over IPsec
![[IPsec-img-20260927-180040.png]]
Original packet encapsulated by [[Networking/Virtualization/Generic Routing Encapsulation (GRE)|GRE]], then resulting GRE packet protected by IPsec
- Config is layered, not merged: GRE tunnel handles encapsulation, and an IPsec profile handles protection
- GRE packets can also be protected by a crypto map whose ACL matches GRE between the tunnel endpoints (legacy)

### Virtual Tunnel Interface (VTI)
Tunnel interface's own encapsulation is IPsec itself
- Same routing and multicast support as GRE over IPsec, without GRE's extra header

**Static VTI (SVTI)**
Point-to-point / One fixed known peer per tunnel interface
- Used for Site-to-site VPN between two known endpoints

**Dynamic VTI (DVTI)**
Virtual-template interface clones a virtual-access interface per incoming peer
- Many peers not individually known in advance
- Hub terminating many remote/spoke peers (e.g. FlexVPN, remote-access VPN)

## SPD (Security Policy Database)
SPD uses traffic selectors and policy to decide whether traffic is discarded, bypasses IPsec, or is protected
- matching policy identifies the required processing and SA negotiation/lookup; selectors can include addresses, protocol, and ports
![[Attachments/Cybersecurity/IPsec/Exported image 20260724140918-4.png|IPSec Outbound Processing Outbound IP packet e.g.,...]]
![[Attachments/Cybersecurity/IPsec/Exported image 20260724140920-5.png|IPSec Inbound Processing Deliver packet to higher ...]]

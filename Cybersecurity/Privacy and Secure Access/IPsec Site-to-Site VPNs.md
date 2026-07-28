---
type: concept
domain: cybersecurity
status: imported
aliases:
  - IPSec (Site-to-Site)
sources:
  - https://www.rfc-editor.org/rfc/rfc4301
  - https://www.rfc-editor.org/rfc/rfc4303
  - https://www.rfc-editor.org/rfc/rfc7296
---

# IPsec Site-to-Site VPNs

A site-to-site IPsec VPN applies IP-layer security policy between gateways or
hosts, often to connect networks across an untrusted provider.

- In tunnel mode, the original IP packet is protected inside ESP or AH and a
  new outer IP header addresses the security gateways
- ESP commonly provides confidentiality, integrity, data-origin
  authentication, and anti-replay protection according to the negotiated SA
- Basic policy-based site-to-site configurations commonly protect selected
  unicast traffic. Multicast, broadcast-like discovery, and dynamic routing
  depend on the VPN interface/overlay and platform; they are not universally
  forbidden by IPsec
 
## SA (Security Association)

An SA is a one-way set of security parameters used to process protected
traffic. Bidirectional communication normally uses at least two IPsec SAs.

- Endpoints maintain algorithms, keys, sequence state, lifetimes, selectors,
  and related parameters
- Calling IPsec “connection-oriented” is misleading: IP remains connectionless,
  while the implementation maintains SA state

![[Attachments/Cybersecurity/IPsec Site-to-Site VPNs/Exported image 20260724140908-0.png|headquarters Internet branch office 200.168.1.100 ...]]

### SAD (Security Association Database)

Each endpoint stores active SA state in its SAD.

- Outbound processing selects an SA according to security policy
- Inbound processing uses the SPI together with destination/protocol context to
  find the SA and validate/process the packet
 
**SAD Entry Parameters**

- Sequence number counter
- IPsec mode
    - AH Information
    - ESP Information
- Lifetime of the SA
 
### IKEv2: Internet Key Exchange / RFC 7296

IKEv2 authenticates peers and negotiates an IKE SA plus Child SAs for IPsec,
avoiding manual per-SA keying.

- It negotiates algorithms and traffic selectors and derives keys from an
  authenticated Diffie-Hellman exchange and other inputs
- IKEv2 and TLS have different state machines and security models; similarity
  is limited to both being authenticated key-establishment protocols
 
## IPsec Formats

Set of formats to implement security
 
### ESP (Encapsulating Security Payload) / RFC4303

Can provide confidentiality plus integrity/data-origin authentication and
anti-replay. Modern suites commonly use AEAD; exact services depend on the SA.
 
### AH (Authentication Header) / RFC4302

Provides integrity, data-origin authentication, and anti-replay without
confidentiality. AH also authenticates immutable IP-header fields and is
incompatible with ordinary NAT changes, so ESP is much more common.
 
## Operation Mode

![[Attachments/Cybersecurity/IPsec Site-to-Site VPNs/Exported image 20260724140910-1.png|Formats Transport mode Transport mode with AH with...]]

### Transport Mode

Protects IP payload received from layers above (Higher layer TCP, UDP, ICMP..)

- IP header not encrypted
 
### Tunneling Mode

The complete original IP packet is encapsulated as the protected inner packet.

- New IP header added by Firewall/Routers
- End hosts or security gateways can be IPsec endpoints

![[Attachments/Cybersecurity/IPsec Site-to-Site VPNs/Exported image 20260724140912-2.png|encrypted, cant be read VPN IP Header Header Route...]] ![[Attachments/Cybersecurity/IPsec Site-to-Site VPNs/Exported image 20260724140913-3.png|enchilada authenticated encrypted new IP ESP origi...]]

**Example ESP tunnel-mode outbound processing**

1. Add any required padding, pad length, and next-header value in the ESP
   trailer.
2. Encrypt the protected payload and trailer when confidentiality is enabled.
3. Prepend the ESP header containing the SPI and sequence number.
4. Generate an integrity tag over the fields specified by the selected
   algorithm. This can be an AEAD tag and is not necessarily HMAC.
5. In tunnel mode, prepend a new outer IP header.
 
ESP Trailer:

- Padding for block ciphers
- Next header points to original IP header

ESP Header:

- SPI (Security Parameter Index), ID for SA
- Sequence Number to thwart replay attacks

ESP authentication data is produced by the negotiated integrity or AEAD
algorithm. The outer IP header is not covered by ESP integrity protection.
 
**GRE (Generic Routing Encapsulation) over IPsec**
The original packet is encapsulated by GRE, then the resulting GRE packet is
protected by IPsec.

- GRE can carry multicast and multiple network-layer protocols, enabling
  routing adjacencies on platforms/designs that otherwise use a policy-based
  IPsec tunnel
- Route-based IPsec interfaces can make GRE unnecessary; select the overlay
  based on platform and requirements
 
## SPD (Security Policy Database)

The SPD uses traffic selectors and policy to decide whether traffic is
discarded, bypasses IPsec, or is protected. A matching policy identifies the
required processing and SA negotiation/lookup; selectors can include addresses,
protocol, and ports. ![[Attachments/Cybersecurity/IPsec Site-to-Site VPNs/Exported image 20260724140918-4.png|IPSec Outbound Processing Outbound IP packet e.g.,...]]
![[Attachments/Cybersecurity/IPsec Site-to-Site VPNs/Exported image 20260724140920-5.png|IPSec Inbound Processing Deliver packet to higher ...]]

## DMVPN (Dynamic Multipoint VPN)

DMVPN is a Cisco architecture combining multipoint GRE, NHRP, dynamic routing,
and IPsec so spokes can discover and create direct protected paths.

- Configuration Simplicity of hub-and-spoke, Efficiency of direct spoke-to-spoke communication

![[Attachments/Cybersecurity/IPsec Site-to-Site VPNs/Exported image 20260724140921-6.png|2 The hub router gives each router 1 Configure IPs...]]

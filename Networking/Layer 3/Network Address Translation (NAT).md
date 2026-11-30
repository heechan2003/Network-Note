---
type: concept
domain: networking
status: reviewed
aliases:
  - NAT
  - NAT (Network Address Translation)
  - STUN
  - Session Traversal Utilities for NAT
  - Teredo
sources:
  - https://www.rfc-editor.org/rfc/rfc8489
  - https://www.rfc-editor.org/rfc/rfc8656
commands:
  - "[[Networking/Cisco IOS/Commands/NAT (Cisco IOS)|NAT (Cisco IOS)]]"
---

# Network Address Translation (NAT)
![[Attachments/Networking/Network Address Translation (NAT)/Exported image 20260724103510-0.png|Screenshot 20250805 at 7.27.12 PM.png]]
NAT commonly translates [[Networking/Layer 3/Subnetting#Private and Loopback Prefixes|private IPv4 ranges]] to public addresses

## Source NAT
![[Attachments/Networking/Network Address Translation (NAT)/Exported image 20260724103512-1.png|R1 translates 192.168.0.167 to 203.0.113.1 Src Dst...]]
Changes the source address of selected traffic
Source NAT can map one address to another address or a pool
- Basic source NAT replaces the source IP; PAT can also replace the source port
- Inside Source: inside local IP address to inside global IP address
- Outside Source: outside global IP address to outside local IP address
- Incoming packets (destination IP address) are mapped back (outside and inside)
- Maintains NAT translation table

|NAT Term|Meaning|
|---|---|
|inside local|IP address of the inside host / from local network perspective|
|inside global|ip address of the inside host / from outside host perspective|
|outside local|ip address of the outside host / from local network perspective|
|outside global|ip address of the outside host / from outside network perspective|
### Order of operations
**Inside to Outside**
![[Network Address Translation (NAT)-img-20260914-212919.png]]
routing lookup happens first (on the real destination), then the source is translated on egress

**Outside to Inside**
![[Network Address Translation (NAT)-img-20260914-212954.png]]
translation happens first (destination rewritten from inside-global to inside-local), then the routing lookup is made on the now-translated address

### Static NAT
Statically configuring one-to-one mappings of inside local IP addresses to inside global IP addresses
- Permanent
![[Attachments/Networking/Network Address Translation (NAT)/Exported image 20260724103513-2.png|Src Dst Src Dst 192.168.0.167 8.8.8.8 100.0.0.1 8....]] 
### Dynamic NAT
Router dynamically maps inside local addresses to inside global addresses as needed
- Temporary
- ACL identifies which traffic should be translated
    - source IP permitted, source IP will be translated
    - source IP denied, source IP not translated / not dropped
- NAT pool is used to define the available inside global addresses
![[Attachments/Networking/Network Address Translation (NAT)/Exported image 20260724103515-3.png|On R1 ACL 1 permit 192.168.0.024 deny any POOL1 10...]]

**Exhausted NAT pool:**
A new translation cannot be created until an address becomes available; affected traffic is dropped or left untranslated according to the configured rule and implementation

**PAT (Port Address Translation / NAT Overload)**
Translates IP address and port number
- Unique port for each communication flow, single public IP address = different internal hosts
- Ports not changed for internal local if already unique
![[Attachments/Networking/Network Address Translation (NAT)/Exported image 20260724103516-4.png|Src Dst Src Dst 192.168.0.16754321 8.8.8.853 100.0...]]

## NAT Virtual Interface
NAT behaves symmetrically without difference between inside or outside interface
- Determines NAT direction from routing context and configured NAT rules
- Removes classic direction-dependent ordering


![[Network Address Translation (NAT)-img-20260910-215939.png]]
### Procedure
1. Routing lookup when packet is received
2. NAT translated if required
3. Another routing lookup before packet is forwarded

## NAT Traversal
NAT blocks connections started from outside: an outside peer cannot reach an inside host until that host has created a mapping
- Peer-to-peer applications (e.g. VoIP, WebRTC) work around this with helper protocols

**NAT Mapping Behavior**
Endpoint: remote destination
- Endpoint-independent mapping: the host keeps one inside global address and port for every destination, so any peer can reach it at that address
- Endpoint-dependent ("symmetric") mapping: NAT creates a new mapping per destination / mapping is valid only toward the destination that created it and packets from other peers are dropped

### STUN (Session Traversal Utilities for NAT)
Lightweight network protocol that helps devices behind a router/firewall discover their public IP address and port number
- TURN relays traffic through a server when no direct path works, at the cost of bandwidth and latency
- STUN is a building block for ICE, not a complete traversal solution
- The learned address is reusable by other peers only with endpoint-independent mapping / with symmetric mapping it is valid only toward the STUN server

**Operation**
1. The host behind NAT sends a Binding Request from its inside local address to a public STUN server (UDP/TCP 3478, TLS/DTLS 5349)
2. The NAT device translates the source to its inside global address and PAT port
3. The STUN server copies the source address and port it saw into the Binding Response
4. The host learns its own inside global address and PAT port which it cannot see locally

### Teredo
Legacy transition technology that tunnels IPv6 over UDP/IPv4 for a host behind some kinds of NAT (UDP 3544)
- Native IPv6 or an operator-managed transition mechanism is preferable when available
![[Attachments/Networking/Network Address Translation (NAT)/Exported image 20260724140541-0.jpeg|chalk_0902img3.jpg]]

**Teredo client:** End host
**Teredo server:** Assists a client with address configuration and NAT discovery
**Teredo relay:** Forwards traffic between Teredo clients and native IPv6 networks

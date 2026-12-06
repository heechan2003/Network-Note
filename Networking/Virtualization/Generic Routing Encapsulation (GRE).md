---
type: concept
domain: networking
status: draft
aliases:
  - GRE
  - Generic Routing Encapsulation
  - mGRE
  - Multipoint GRE
sources:
  - https://www.rfc-editor.org/rfc/rfc2784
  - https://www.cisco.com/c/en/us/support/docs/ip/generic-routing-encapsulation-gre/25885-pmtud-ipfrag.html
  - https://www.cisco.com/c/en/us/support/docs/ip/generic-routing-encapsulation-gre/63760-gre-keepalives-63760.html
commands:
  - "[[Networking/Cisco IOS/Commands/GRE (Cisco IOS)|GRE (Cisco IOS)]]"
---

# Generic Routing Encapsulation (GRE)
Protocol that encapsulates packets in order to route other protocols over IP network
- Builds an [[Networking/Virtualization/Overlay Networking|overlay]] tunnel across the underlying IP network between two tunnel endpoints
- Stateless and connectionless: no flow control, error recovery, ordering guarantees
- [[#Keepalives|Keepalive]] is a separate liveness check layered on top not a GRE property
- IP Protocol 47 / RFC 2784
- [[Cybersecurity/Privacy and Secure Access/IPsec#GRE over IPsec|GRE over IPsec]]: GRE handles the encapsulation of traffic a policy-based IPsec SA couldn't otherwise carry (multicast routing hellos, non-IP payloads)

## GRE Encapsulation
### GRE Header
![[Generic Routing Encapsulation (GRE)-img-20260927-160139.png]]

| Field                     | Purpose                                                                                        |
| ------------------------- | ---------------------------------------------------------------------------------------------- |
| C/K/S                     | single-bit flags indicating presence of checksum, key, seq                                     |
| Protocol Type             | Identifies the encapsulated payload's protocol                                                 |
| Checksum                  | Enabled by a flag bit / covers the GRE header and payload                                      |
| Key                       | Distinguishes traffic when a router terminates multiple GRE tunnels between the same endpoints |
| Sequence Number           | Lets the receiver detect reordering / GRE itself does not resequence or retransmit             |
| Recur (Recursion Control) | 3-bit field limiting how many times a packet can be re-encapsulated                            |
| Ver (Version)             | 0: Standard GRE / 1: PPTP                                                                      |
| R/s/Routing               | Legacy                                                                                         |

### Process
**Outbound (encapsulating router)**
1. Router receives or generates the original packet addressed with the inner (payload) IP header
2. Original packet is routed to the tunnel interface based on the routing table
3. GRE header added directly in front of the original packet with Protocol Type set to the payload's protocol
4. New outer IP header added using
	- Tunnel source as source IP address
	- Tunnel destination as destination IP address
5. Resulting packet (outer IP + GRE + original packet) forwarded out the physical interface toward the transport network

**Inbound (decapsulating router)**
1. Receiving router sees IP protocol 47 addressed to itself and passes the packet to GRE process
2. Outer IP header and GRE header are stripped off
3. Original packet is handed to the payload's protocol (per Protocol Type) for normal processing or further routing

## Keepalives
Without keepalives, the tunnel stays up while a route to the destination exists, even if the far end is dead
- Sender encapsulates a reply addressed back to itself: the far end decapsulates and routes it back so only one end needs configuration
- Missing replies beyond the retry count take the sender's tunnel line protocol down

## Tunnel MTU
Encapsulation adds overhead: payload sized for physical MTU no longer fits
- 20-byte outer IP header + 4-byte GRE header
- IPsec protection adds further overhead
- 1400 bytes: common conservative tunnel IP MTU

### IP MTU
Sets the largest inner IP packet the tunnel accepts: [[Networking/Layer 3/IPv4#Fragmentation Process|IPv4 fragmentation and path MTU discovery]]

### TCP MSS clamping
Router rewrites the MSS option in TCP SYN packets crossing the tunnel interface both hosts send segments that fit without fragmentation
- MSS = tunnel IP MTU − 40 (20-byte IPv4 header + 20-byte TCP header) / e.g. 1360 for an IP MTU of 1400
- Applies only to TCP

## GRE Interface Types
### Point-to-Point GRE
Single logical link between two endpoints
- Each tunnel interface has one fixed source and destination
- Requires one tunnel interface per remote peer (e.g. full-mesh design needs a full mesh of tunnels)

### Multipoint GRE (mGRE)
![[Generic Routing Encapsulation (GRE)-img-20260927-161509.png]]
Single tunnel interface can reach multiple remote endpoints / no per-peer destination
- Relies on NHRP to resolve a spoke's NBMA (transport) address from its tunnel IP address, since no static destination is configured
- Reduces the tunnel interface count on a hub from one per spoke to one, and is the building block for [[Networking/Layer 3/Dynamic Multipoint VPN (DMVPN)|DMVPN]]

## Recursive Routing
Occurs when the route to the tunnel destination itself resolves back through the tunnel interface via a default route or a summary learned over the tunnel

**Example**
![[Generic Routing Encapsulation (GRE)-img-20260927-170657.png]]
1. R1's Tunnel Configured
	- Tunnel Source: 192.168.12.1 (R1)
	- Tunnel Destination: 192.168.23.3 (R3)
2. R1 needs a route to 192.168.23.0/24 to build GRE-encapsulated packet
3. R1 learns 192.168.23.0/24 via Fa0/0 toward R2 / Route to 192.168.23.3 points out the physical interface not Tunnel0
4. R1 also runs routing protocol over Tunnel0
	- R3 advertises a default route or a summary that covers 192.168.23.0/24 back across the tunnel
	- Route can become the preferred (or only) match for 192.168.23.3
5. R1's routing table now reaches 192.168.23.3 via Tunnel0
	- Recursive Routing: Building a packet for Tunnel0 requires first reaching 192.168.23.3
6. IOS detects this recursion and takes Tunnel0's line protocol down
	- `%TUN-5-RECURDOWN`

**Fix**
Keep destination reachable only via the specific route learned outside the tunnel
- Avoid advertising a default route or summary over the tunnel that would cover it
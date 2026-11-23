---
type: concept
domain: networking
status: draft
aliases:
  - LISP
  - Locator/ID Separation Protocol
sources:
  - https://www.rfc-editor.org/rfc/rfc9300
  - https://www.rfc-editor.org/rfc/rfc9301
---

# Locator ID Separation Protocol (LISP)
Mapping and encapsulation protocol
- Also used outside the Internet: data center, campus, WAN, host mobility, IPv4-to-IPv6 transition, control plane of SD-Access
- RFC 6830

### Routing Scalability
Internet routing table problems LISP was built to address

**Disaggregation**
More specific routes injected to routing tables: grows table size (memory, FIB)
- Multihoming: Customer connect to different ISPs and advertise their provider-independent address space (PI)
- Traffic Engineering: Common practice to advertise more specific route

**Routing Instability**
Route churn: every route change costs router CPU for recomputation and FIB updates
- Amplified by disaggregation
- Also caused by link failures, policy changes, and failover events

## IP Separation
Traditional IP address carries both functions
- identity: device identification
- location: location of device in the network / used for routing

### LISP Namespace
**Endpoint Identifier (EID)**
Identity: Assigned to hosts like computers, laptops, printers, etc
- Ordinary host IP address inside a LISP site

**Routing Locators (RLOC)**
Location: Assigned to routers
- IP address of an xTR's Internet-facing or core-facing interface
- RLOC address used to reach EIDs
- Core only needs routes to RLOCs, not to every EID prefix / smaller and stable

## LISP Environment
![[Attachments/Networking/Locator ID Separation Protocol (LISP)/Locator ID Separation Protocol (LISP)-img-20260927-212813.png]]

| Environment          | Function                                                                                                               |
| -------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| LISP Site            | EID namespace / site where LISP routers and EIDs reside                                                                |
| non-LISP Site        | Site that doesn't use LISP reached through proxy routers / Internet, data center                                       |
| RLOC Space           | [[Networking/Virtualization/Overlay Networking\|Underlay]]: Internet or core network between sites / routes only RLOCs |
| LISP Mapping Service | Infrastructure that handles EID-to-RLOC mappings                                                                       |

### LISP Routers
| Role                        | Function                                                                           |
| --------------------------- | ---------------------------------------------------------------------------------- |
| ITR (Ingress Tunnel Router) | LISP-encapsulates packets from local EIDs going outside the LISP site              |
| ETR (Egress Tunnel Router)  | De-encapsulates LISP packets arriving from outside and forwards them to local EIDs |
| xTR                         | Performs both ITR and ETR functions (most LISP routers)                            |
| PITR (Proxy ITR)            | Acts as ITR for traffic from non-LISP sites toward EIDs                            |
| PETR (Proxy ETR)            | Acts as ETR for traffic from EIDs toward non-LISP sites                            |
| PxTR                        | Performs both PITR and PETR functions                                              |
| LISP router                 | Any router performing one or more of ITR, ETR, PITR, PETR functions                |

## LISP Control Plane
![[Locator ID Separation Protocol (LISP)-img-20260927-215414.png]]
Resolves EID to an RLOC
- similar to DNS resolving a name to an IP address
- Uses distributed mapping system mapping EIDs to RLOCs
- Pull model: ITR requests only the mappings it needs, on demand
	- Traditional routing protocols (OSPF, BGP) push every route, including unused ones
- Learned mappings are cached in the ITR's map cache and programmed into its FIB
- Control plane messages use UDP port 4342

## LISP Data Plane
ITR encapsulates the original packet in IP/UDP (IP-in-IP/UDP)
- Outer header uses RLOC addresses / inner header keeps the original EID addresses
- EID and RLOC are independent address families
	- Any combination of (IPv4/IPv6) RLOCs with (IPv4/IPv6) EIDs
- Outer LISP UDP encapsulation
	- Identifies packets as LISP / Data plane uses UDP destination port 4341
	- Spreads flows as across ECMP (equal-cost multipath): core routers pick ECMP path by hashing 5-tuple (source/dest IP, protocol, source/dest port)
	- Addresses polarization: every flow between two sites hash to same path

![[Locator ID Separation Protocol (LISP)-img-20260927-220241.png]]

| Header             | Contents                                                                                                                                                                       |
| ------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Outer IP header    | Source: ITR RLOC / Destination: ETR RLOC                                                                                                                                       |
| Outer UDP header   | Destination port 4341 / source port chosen by the ITR per flow so equal-cost multipaths (ECMP) are used (no polarization)                                                      |
| LISP header        | Includes LISP information needed to forward the packet<br>Flags, nonce/map version, and 24-bit Instance ID (Unique Identifier that keeps overlapping EIDs apart in LISP sites) |
| Original IP header | Source and destination EIDs as sent by the host                                                                                                                                |

## LISP Mapping System
| Role              | Function                                                                               |
| ----------------- | -------------------------------------------------------------------------------------- |
| MS (Map Server)   | Learns EID prefixes registered by ETRs and stores them in EID-to-RLOC mapping database |
| MR (Map Resolver) | Receives map requests from ITRs and resolves them by consulting the MS                 |
| MS/MR             | MS and MR functions on the same device                                                 |

### Map-Register and Map-Notify
![[Locator ID Separation Protocol (LISP)-img-20260927-222613.png]]
1. ETR sends Map-Register to MS with its configured EID prefixes and RLOC
	- Only subnets configured as EID prefixes are registered / other subnets are forwarded natively
2. MS stores the EID-to-RLOC mapping and replies with Map-Notify (UDP 4342 source and destination)

### Map-Request and Map-Reply
![[Locator ID Separation Protocol (LISP)-img-20260927-224022.png]]
1. H1 wants to communicate with H2
	1. Traditional Routing used to reach ITR
	2. Host sends the packet toward the ITR
2. ITR checks whether LISP should handle the packet / lookup in FIB table
	- Is there an entry that matches 192.168.2.102 (H2)
		- Yes: Regular Routing
		- No: LISP encapsulation if any of following checks are true
			- there is a default route
			- there is no route
			- there is a route with Null0 as next hop
	- Is source IP a registered EID-prefix in local map-cache
		- No: Regular Routing
		- Yes: ITR selects UDP source port, sets UDP dest port 4342, sends encapsulated Map-Request to MR for 192.168.2.102 (H2)
3. MR forwards Map-request through the MS to authoritative ETR
	- MS/MR on same device
4. ETR sends a Map-Reply with the EID-to-RLOC mapping directly to the ITR
	- ETR may set the proxy map reply flag (P-bit) so the MS answers map requests for it
	- ITR receives the Map-Reply from ETR or MS and installs the EID-to-RLOC mapping in its local map-cache and FIB for forward LISP encapsulation traffic

## LISP Data Path
![[Locator ID Separation Protocol (LISP)-img-20260927-225952.png]]
1. ITR receives a packet from H1 (EID: 192.168.1.101) destined to H2 (EID: 192.168.2.102)
2. ITR finds matching entry in FIB and retransmits LISP encapsulated IP packet to ETR:
	- Source IP: RLOC address from ITR (192.168.123.1)
	- Dest IP: RLOC address from ETR (192.168.123.2)
	- Source UDP port: selected by ITR (32000)
	- Dest UDP port: 4341
	- Packet is routed across RLOC space using RLOC addresses only
3. ETR de-encapsulates and forwards the original packet to the destination EID

## LISP Proxy ETR
Lets a LISP site reach a non-LISP site
- PETR registers no EIDs because it connects to non-LISP sites
![[Locator ID Separation Protocol (LISP)-img-20260927-230653.png]]
1. H1 sends IP packet to S1 (3.21.157.243)
2. ITR sends a Map-Request to MR forwarded through to MS
3. MS doesn't find matching EID, replies with Negative Map-Reply with the shortest non-LISP prefix covering the destination
	- largest possible prefix that touches destination without touching any EID prefix
4. ITR caches the prefix and LISP-encapsulates matching traffic to PETR's RLOC
	- ITR must be locally configured with PETR to use after a negative map reply
5. PETR de-encapsulates the traffic and forwards it natively to S1

## LISP Proxy ITR
Lets a non-LISP site reach a LISP site
![[Locator ID Separation Protocol (LISP)-img-20260927-232623.png]]
1. PITR receives traffic from S1 with destination H1 (192.168.1.101)
2. PITR sends Map-Request to MR through to MS
3. MS forwards Map-Request to ETR
4. ETR replies to PITR directly with Map-Reply containing EID-to-RLOC mapping
5. PITR encapsulates IP packet and forwards to ETR
6. ETR receives LISP encapsulated IP packet, de-encapsulates and forwards IP packet to H1
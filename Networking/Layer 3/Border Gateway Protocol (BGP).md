---
type: concept
domain: networking
status: draft
sources:
  - https://www.rfc-editor.org/rfc/rfc4271
  - https://www.rfc-editor.org/rfc/rfc4760
  - https://www.rfc-editor.org/rfc/rfc7311
  - https://www.rfc-editor.org/rfc/rfc7454
  - https://www.rfc-editor.org/rfc/rfc6996
  - https://www.cisco.com/c/en/us/td/docs/routers/ios/config/17-x/ip-routing/b-ip-routing/m_irg-basic-net-0.html
  - https://www.cisco.com/c/en/us/td/docs/routers/ios/config/17-x/ip-routing/b-ip-routing/m_irg-external-sp-0.html
  - https://www.cisco.com/c/en/us/td/docs/routers/ios/config/17-x/ip-routing/b-ip-routing/m_irg-soft-config.html
  - https://www.cisco.com/c/en/us/td/docs/routers/ios-xe/ip-routing/b-ip-routing/m_irg-overview-0.html
  - https://www.cisco.com/c/en/us/support/docs/ip/border-gateway-protocol-bgp/13753-25.html
commands:
  - "[[Networking/Cisco IOS/Commands/BGP (Cisco IOS)|BGP (Cisco IOS)]]"
---

# Border Gateway Protocol (BGP)
Routing between Networks/ISPs
- Exchange routing information between AS and give administrators control over how internet traffic enters and leaves their network
![[Attachments/Networking/Border Gateway Protocol (BGP)/Border Gateway Protocol (BGP)-img-20260831-143815.png]]

## BGP Neighbor
BGP neighbor is a logical TCP peer, not necessarily a directly connected router
- iBGP can operate across intermediate routers when IP reachability exists
- eBGP expects directly connected peers by default and requires eBGP multihop for a non-direct peer

### BGP Session
Each peer both listens on port 179 and opens TCP connection to the other
- Active side: initiates TCP from random source port to the peer's port 179
- Passive side: accepts the connection on port 179
- Collision detection: when both connections form at once BGP keeps the one initiated by the peer with the higher router ID and closes the other

### BGP States
Normal progression `Idle` → `Connect` → `OpenSent` → `OpenConfirm` → `Established` / `Active` is the TCP retry branch, not a successful state
![[Attachments/Networking/Border Gateway Protocol (BGP)/Border Gateway Protocol (BGP)-img-20260831-224002.png]]

| State       | Purpose                                                                                                                        |
| ----------- | ------------------------------------------------------------------------------------------------------------------------------ |
| Idle        | Initial or reset state; waits for a start event (new BGP neighbor or established BGP neighbor reset) and initializes resources |
| Connect     | Waits for the TCP three-way handshake to complete                                                                              |
| Active      | Retries the TCP connection after an unsuccessful attempt                                                                       |
| OpenSent    | TCP is established; sends an OPEN and waits for the peer's OPEN                                                                |
| OpenConfirm | A valid OPEN was received; waits for a KEEPALIVE                                                                               |
| Established | Neighbor adjacency is complete; exchanges UPDATE and KEEPALIVE messages                                                        |
### BGP Messages
**Message Header**
Fixed 19-byte header / whole message: 19–4096 bytes

| Field  | Size     | Purpose                                                                 |
| ------ | -------- | ----------------------------------------------------------------------- |
| Marker | 16 bytes | All ones; retained for compatibility                                    |
| Length | 2 bytes  | Total message length including the header                               |
| Type   | 1 byte   | Message type: 1 = OPEN, 2 = UPDATE, 3 = NOTIFICATION, 4 = KEEPALIVE     |

**OPEN Message**
Used to establish BGP session after TCP handshake, Negotiates and Accepts
- Version: BGP version routers are using (Version 4)
- My AS: AS number of the BGP Router (Decided iBGP / eBGP)
- Hold Time: Default 180 seconds
	- No keep-alive or update from other side for the duration will tear down BGP session
	- Uses smaller hold time proposed in BGP peers OPEN message
- BGP Identifier: Local BGP router ID (router-id / loopback / physical)
- Optional Parameters

**UPDATE Message**
Used to exchange routing information
- Advertised Prefixes also referred as NLRI (Network Layer Reachability Information)

| Information                 | Purpose                                                                                                     |
| --------------------------- | ----------------------------------------------------------------------------------------------------------- |
| Withdrawn Route Length      | Shows length of Withdrawn Routes field in bytes                                                             |
| Withdrawn Routes            | Shows all prefixes that should be removed from BGP table                                                    |
| Total Path Attribute Length | Total length of Path Attributes field                                                                       |
| Path Attributes             | BGP attributes describing the path to a prefix<br>Attribute Flags tell a router how to process an attribute |

**KEEPALIVE Message**
Periodic keepalive messages (default 60 seconds)
- Header only (19 bytes, no body)
- Interval is one-third of the negotiated hold time / Cisco IOS defaults: 60s
- Hold time 0 disables keepalives and the hold timer

**NOTIFICATION Message**
Used when error occurs which will result in termination of BGP neighbor adjacency
- Sent in OpenSent, OpenConfirm, or Established, once TCP is up
- TCP failure closes the session without a NOTIFICATION
- TCP session cleared, all entries from BGP neighbor removed from table, update messages with route withdrawal sent to BGP neighbors

## iBGP
BGP between routers within the same Autonomous System (AS)
- Carries locally originated and externally learned BGP routes across an AS
- Requires underlying IP reachability (IGP, connected, static routes)
- iBGP carries external routes while the IGP carries only internal reachability such as BGP next hops

### iBGP Split Horizon
iBGP speaker advertises locally originated and eBGP-learned routes directly to all its iBGP peers, but does not relay a route received from another iBGP peer (Full Mesh)
- `x*(x-1)/2` required adjacencies for `x` routers
![[Border Gateway Protocol (BGP)-img-20260831-221448.png]]

**Route reflector**
iBGP router allowed to relay iBGP-learned routes to its clients replacing the full mesh with hub-and-spoke peering
- ORIGINATOR_ID and CLUSTER_LIST prevent reflection loops
![[Border Gateway Protocol (BGP)-img-20261027-181831.png]]

**Confederation**
Alternative to route reflectors: splits one AS into member sub-ASes that peer with eBGP-like sessions, so the full mesh is needed only inside each member AS
- Outside peers still see a single AS

### iBGP Advertisement
![[Attachments/Networking/Border Gateway Protocol (BGP)/Border Gateway Protocol (BGP)-img-20260831-165617.png]]
AS3 wants to reach a prefix in AS1:
1. R1 advertises the AS1 prefix to R2 through eBGP
2. R2 advertises the prefix to R4 through iBGP. By iBGP default, R2 preserves R1 as the next hop, so R4 must have a route to R1
3. If R4 cannot reach R1, `next-hop-self` makes R2 the next hop in the advertisement to R4. R4 then sends traffic to R2, which forwards it to R1
	- R4 uses [[Networking/Layer 3/Routing Fundamentals#Recursive Resolution|Recursive Resolution]] to reach the advertised next hop through R3
	- Alternatives: any route to the original next hop works (e.g. advertising R1–R2 link subnet in BGP or an IGP or a static route on R4)
	- Route reflectors do not fix: reflected routes keep their original next hop
4. R4 advertises the prefix to R5 through eBGP and normally changes the next hop to R4. R5 therefore sends traffic to R4

## eBGP
BGP between routers in different autonomous systems
- AS that advertises its own prefixes to the Internet needs a public AS number
	- private AS (64512 - 65534 or 4200000000 - 4294967294) must not appear in internet routes
- Provider can peer with a customer using a private AS and strip that AS from the AS_PATH before advertising the customer's routes upstream

### eBGP Advertisements
**Default Route**
![[Attachments/Networking/Border Gateway Protocol (BGP)/Border Gateway Protocol (BGP)-img-20260831-151954.png]]
Advertise only a default route
- Require fewest resource
- Customer network doesn't know routes inside each ISP
- Could lead to suboptimal routing

**Partial Routing Updates**
Advertise Partial Routing Table + Default route
- Might include all IP address space that ISPs have assigned to their customer
- Less sup-optimal routing

**Full Internet Routing Table**
Advertise Full internet routing table
- Requires more resources but best routing decisions

### eBGP Multihop
Multihop permits peering through non-directly-connected addresses
- eBGP normally expects directly connected peer addresses and uses TTL 1
- It does not create load balancing; routing and ECMP determine which links carry the traffic

## Route Policy
BGP policy controls which routes a router accepts, advertises, or prefers
- acts on routing information in BGP UPDATE messages / not filtering user packets
- Policy is applied per neighbor and address family
- Filtering: Permits or denies the entire route
- Path manipulation: Retains the route but changes an attribute
- A route map can combine a match condition with either a filtering decision or an attribute change (Path manipulation)

**Policy Direction**: Route denied by policy is unavailable in that direction

| Direction | Domain                                                                                                    | Influences                             |
| --------- | --------------------------------------------------------------------------------------------------------- | -------------------------------------- |
| Inbound   | Routes that are accepted from a neighbor and can modify their attributes before local best-path selection | how the local AS sends traffic outward |
| Outbound  | Routes that are advertised to a neighbor and which attributes are sent                                    | how another AS sends traffic inward    |

### Communities
Tags that can be added to one or more prefixes advertised to BGP neighbors
- Communities do not change best-path selection by themselves / route policy matches a tag and then filters the route or changes an attribute
- Route can carry multiple communities
- 32 bit values, Format: (`AS:value`)
- Cisco IOS does not send communities to a neighbor by default / must be explicitly enabled `neighbor send-community`

Well-known communities from most to least restrictive:

| Community      | Advertisement scope                                       |
| -------------- | --------------------------------------------------------- |
| `NO_ADVERTISE` | Do not advertise to any BGP peer                          |
| `LOCAL_AS`     | Do not advertise beyond the local confederation member AS |
| `NO_EXPORT`    | Do not advertise beyond the AS or confederation boundary  |
| `INTERNET`     | Advertise normally, subject to other policy               |
- Without a confederation, `LOCAL_AS` and `NO_EXPORT` behave the same
- Sender attaches the community any router holding the route obeys it

### Prefix Filtering
Permits or denies routes according to their NLRI destination prefix and prefix length
- [[Networking/Cisco IOS/Commands/IP Prefix Lists (Cisco IOS)|IP prefix lists]] are the clearest modern tool for directly expressing a prefix and optional length range
- BGP distribute-list can use a standard or extended IP ACL as a route filter

### AS_PATH Policy
**Filtering**
Permits or denies a route according to the ASes listed in its AS_PATH attribute
- regex can match an AS that originated the route, appears anywhere in the path, or is the directly connected neighboring AS
- Filtering by AS_PATH removes the entire matching route

**Prepending**
Path manipulation: adds the local AS number multiple times to make the path appear longer and less preferred
- Keeps the route unlike filtering
- Applied outbound to influence inbound traffic

### Prevent Transit AS
Transit AS advertises routes learned from one eBGP neighbor to another and can carry traffic between them
- Multihomed enterprise normally wants ISP redundancy without providing transit
- AS_PATH loop prevention does not provide this policy because it only rejects a route containing the router's own AS
![[Attachments/Networking/Border Gateway Protocol (BGP)/Border Gateway Protocol (BGP)-img-20260901-192145.png]]

**Prefix-list filtering**
Explicitly allow only the enterprise's owned prefixes outbound
- Preferred method

**Filter-list with an AS-path access list**
permits routes whose AS_PATH is empty before the local AS is added to the eBGP advertisement (locally originated routes) / externally learned routes already contain an AS and are denied.
- Outbound filter matching `^$`

**`NO_EXPORT` community**
Marking a route `NO_EXPORT` tells a BGP router not to advertise it outside the receiving AS
- consistent community policy is required and it should not replace an explicit outbound allow-list

**Distribute-list filtering** 
Standard or extended IP ACL to filter route prefixes
- Legacy method

### Policy Refresh
Existing routes may need to be reprocessed after a BGP policy changes
- Received routes pass through inbound policy before entering the local BGP table

**Route refresh**
Requests the neighbor to resend its routes without resetting the session or retaining an extra route copy
- Preferred

**Soft reconfiguration inbound**
Stores each neighbor's unmodified received routes so inbound policy can be reapplied locally
- works without route refresh but consumes additional memory

**Hard reset**
Tears down the TCP session and relearns routes
- disruptive and normally the last choice

## Path Selection
BGP compares candidate paths for the same prefix in order
- Path must first be valid and have a reachable next hop
- The first difference selects the best path
- if tied, BGP continues to the next rule
- By default, only the selected best path is advertised to normal peers, after outbound policy is applied

| Priority | Selection rule                      | Preferred value         |
| -------- | ----------------------------------- | ----------------------- |
| 1        | Weight                              | Highest                 |
| 2        | Local Preference                    | Highest                 |
| 3        | Locally originated                  | Local path              |
| 4        | AIGP metric                         | Lowest                  |
| 5        | AS_PATH length                      | Shortest                |
| 6        | Origin code                         | `i`, then `e`, then `?` |
| 7        | Multi-Exit Discriminator (MED)      | Lowest                  |
| 8        | eBGP path over iBGP path            | eBGP                    |
| 9        | IGP metric to the BGP next hop      | Lowest                  |
| 10       | Age when both paths are eBGP        | Oldest                  |
| 11       | Originator ID or neighbor router ID | Lowest                  |
| 12       | Route-reflector cluster-list length | Shortest                |
| 13       | Neighbor address                    | Lowest                  |

### Weight
![[Border Gateway Protocol (BGP)-img-20260901-145315.png]]
Cisco proprietary first BGP attribute
- Not exchanged between BGP routers: significant only on the router where it is set
- Assigned per path: per neighbor, or per prefix with a route map
- Higher weight preferred
- Default 32768 for locally originated paths / 0 for learned paths

### Local Preference
![[Border Gateway Protocol (BGP)-img-20260901-150400.png]]
Discretionary per-route attribute used to choose the outbound exit for an AS
- value travels with the path inside the AS unlike weight
- Router-wide default assigns the value broadly; Route map assigns it only to matched routes
- Once assigned, it is exchanged with the route across iBGP but never sent to eBGP peers
- Default 100, higher preferred

### Locally Originated
A path originated by the local BGP process is preferred over a learned path
- Path originated by local router through Network Command, Aggregation, Redistribution
- Typically shown with next hop `0.0.0.0` in `show ip bgp`
- Selection condition rather than a path attribute

### AIGP
Accumulated IGP Metric: optional non-transitive attribute carrying an end-to-end IGP path cost across multiple ASes
- Normal BGP compares AS hops only since each AS's IGP metrics are meaningless to other ASes
- AIGP restores a path metric where all ASes share consistent policy
- Enabled per BGP session only between ASes inside the trusted AIGP domain
- Accumulates hop by hop: a router that changes the next hop adds its IGP cost to the previous next hop

### AS_PATH
![[Border Gateway Protocol (BGP)-img-20260901-153453.png]]
Lists the autonomous systems traversed by the advertisement and prevents an AS
from accepting a path containing its own AS number
- A shorter path is preferred
- AS-path prepending repeats an AS number to make a path appear longer and therefore less attractive to other autonomous systems

### Origin
Describes how the prefix originally entered BGP, Order is
- IGP (`i`) means origin through a BGP network statement, does not mean that the route was learned through an IGP
- EGP (`e`) / Legacy, not in BGP table anymore
- incomplete (`?`): Commonly redistribution

### Multi-Exit Discriminator
![[Border Gateway Protocol (BGP)-img-20260901-155717.png]]
MED suggests which entry point a neighboring AS should use to enter the
advertising AS
- By default, MED is normally compared only between paths received from the same neighboring AS
- Exchanged between ASes / Propagated to all routers within the neighbor AS but not passed beyond the receiving AS
- Lower is preferred
- Missing MED: Cisco IOS treats a path received without a MED as MED 0 making it the most preferred
	- MED is still compared when only one path carries it

## Multiprotocol BGP (MP-BGP)
MP-BGP extends BGP, exchange routes for multiple address families
- Each address family has its own routes, neighbor activation, and routing policy

### AFI and SAFI
- **Address Family Identifier (AFI):** Network-layer protocol, IPv4 or IPv6
- **Subsequent Address Family Identifier (SAFI):** Purpose or format of the routes within that protocol, such as unicast or a labeled VPN

### Reachability Extensions
MP-BGP carries nontraditional address-family reachability in two path attributes:
- **MP_REACH_NLRI:** Advertises reachable prefixes and their next-hop information
- **MP_UNREACH_NLRI:** Withdraws prefixes that are no longer reachable

### Capability Negotiation
BGP peers advertise supported AFI and SAFI combinations as capabilities in the
OPEN message
- Both peers must support and activate an address family before they exchange its routes
- Established BGP session proves that the base session is working

### MPLS Layer 3 VPN
Provider edge routers use MP-BGP VPNv4 or VPNv6 routes to carry customer reachability across the provider network:
- A Route Distinguisher makes overlapping customer prefixes unique
- Route Targets control which VRFs import and export the routes
- A VPN label identifies the correct VPN forwarding context at the remote PE

## BGP Design
These designs apply the [[Networking/Fundamentals/Network Topologies#Redundant Internet Connections|redundant Internet connection topologies]] to BGP

| Design           | Connectivity                    | Purpose                              |
| ---------------- | ------------------------------- | ------------------------------------ |
| Single-Homed     | One link to One ISP             | Simple connectivity; No redundancy   |
| Dual-Homed       | Two links to same ISP           | Link, edge-router redundancy         |
| Multi-Homed      | Connections to Multiple ISPs    | Provider redundancy and path control |
| Dual Multi-Homed | Multiple Links to Multiple ISPs | Highest redundancy and complexity    |

---
type: concept
domain: networking
status: reviewed
sources:
  - https://www.rfc-editor.org/rfc/rfc5880.html
  - https://www.cisco.com/c/en/us/td/docs/routers/ios/config/17-x/ip-routing/b-ip-routing/m_irb-bi-fwd-det-0.html
commands:
  - "[[Networking/Cisco IOS/Commands/Routing (Cisco IOS)|Routing (Cisco IOS)]]"
  - "[[Networking/Cisco IOS/Commands/Route Maps (Cisco IOS)#Redistribution|Route Maps (Cisco IOS)]]"
---

# Routing Fundamentals
Determines end-to-end path via routing algorithms and protocols, building the forwarding table
- **Forwarding**: Local action at the router, moves packets to output link using table
- **Default Route**: Least specific route possible 0.0.0.0/0 / Often used to direct traffic to the internet
- **Longest Prefix Matching**: Router receives IP packet, uses destination IP address to decide which interface or next-hop the packet should go to

## Dynamic Routing
![[Attachments/Networking/Routing Fundamentals/Exported image 20260724103352-0.png|ADVERTISEMENT You can reach 192.168.4.024 via me. ...]]
- Advertise routes to other routers
- Exchange routes with peers or neighbors; only some routing protocols form an explicit adjacency state
- Router removes invalid routes
- The router selects the best eligible route according to protocol rules and local policy, then installs it in the routing table
- Route to /32: host route
- Route to network/netmask: network route
 
### Routing Protocol Types
| Type                     | Definition                                                                                                                 |
| ------------------------ | -------------------------------------------------------------------------------------------------------------------------- |
| Distance vector          | no view of topology beyond / Knows only a metric and next hop per destination as advertised by neighbors                   |
| Advanced distance vector | no view of topology beyond / adds neighbor adjacencies, partial triggered updates, loop-free backup path computation       |
| Link state               | Every router floods its own link information, builds an identical topology database, and runs SPF to compute its own paths |
| Path vector              | Learns routes from neighbors with the full AS path attached / used for loop prevention and policy-based selection          |

**IGP (Interior Gateway Protocol):** shares routes within a single AS
  - RIP (Routing Information Protocol): distance vector
  - EIGRP (Enhanced Interior Gateway Routing Protocol): advanced distance vector
  - OSPF (Open Shortest Path First): link state
  - IS-IS (Intermediate System to Intermediate System): link state

**EGP (Exterior Gateway Protocol):** shares routes between different AS
  - BGP (Border Gateway Protocol): path-vector protocol whose route selection is driven by configured policy and path attributes

### Metric
Value of the routes to determine which is best  
Used to compare routes learned via the same routing protocol
 
**ECMP (Equal-Cost Multipath):** Install and distribute traffic across multiple eligible paths with equal routing preference and metric
![[Attachments/Networking/Routing Fundamentals/Exported image 20260724103354-1.png|IGP Metric Explanation Each router in the path cou...]] 
### AD (Administrative Distance)
On Cisco IOS, administrative distance selects between otherwise competing
routes learned from different sources
- Lower AD is preferred. It is a local vendor-defined preference, not an objective security or trustworthiness rating
![[Attachments/Networking/Routing Fundamentals/Exported image 20260724103356-2.png|Route protocoltype AD Route protocoltype AD Direct...]]

## Loopback Interface
Virtual Interface in the router
- Normally remains up while configured and not administratively shut, making it less dependent on any one physical link
- Provides consistent IP address that can be used to reach / identify the router

## Floating Static Route
Change AD of a static route, less preferred than the routes learned by dynamic routing protocol to the same destination. (AD higher than the routing Protocol's AD)
- Route will be inactive unless the route learned by the dynamic routing protocol is removed

## Recursive Resolution
Route can identify another IP address as its next hop instead of naming a directly connected outgoing interface
- Router looks up that next-hop address until it resolves a directly reachable neighbor and outgoing interface
- Resolution is local to the current router, sends frame without changing packet's destination IP address
```text
Destination route: 1.1.1.0/24 via 2.2.2.2
Resolving route:   2.2.2.2/32 via R3
```

## Route Redistribution
Imports routes from one routing source into another routing protocol on a border router that runs both
- Only routes the source protocol installed in the routing table are redistributed plus connected networks that the source protocol covers
- Not transitive: routes redistributed from A into B are not passed on into a third protocol C on the same router
- The destination protocol needs a seed metric, since source metrics are not comparable
	- OSPF assigns metric 20 as type E2 by default
	- EIGRP and RIP need an explicit seed metric for routes from other protocols
- Redistributed routes become external routes and take the destination protocol's external AD

### Redistribution Loops
Two-way (mutual) redistribution at two or more border routers lets a route re-enter the protocol it came from
- suboptimal routing or loop that keeps re-advertising the route after the original network fails

![[Routing Fundamentals-img-20261024-153702.png]]
1. R1 redistributes 1.1.1.0/24 from A into B
2. R2 learns it through B and can redistribute it back into A
	- The re-imported copy carries a new seed metric and possibly a better AD
		- R2 or routers in A may prefer it over the original path

### Loop Prevention
Applied only on border routers

**Route tagging**
set a tag identifying the source protocol as a route is redistributed
- deny routes carrying that tag when redistributing in the other direction
- Internal routers (R3, R4) only carry the tag; they neither set nor check it

**Prefix filtering**
permit only the intended prefixes in each direction with prefix lists or distribute lists

**AD tuning**
raise the AD of external routes so the native path wins over a re-imported copy
- EIGRP already separates internal (90) and external (170) AD
- OSPF uses 110 for both by default

## Routing Summarization
Method creating one summary route that represents multiple network/subsets
- route aggregation or supernetting
- Saves memory, bandwidth, CPU cycle, stability
- More specific routes remain preferred through longest-prefix matching
- Traffic matching unavailable component can be black-holed
- Discard route / Null0 prevent unmatched summary traffic from looping

### Calculation
Aggregates common leading bits shared by all component networks
- Number of common bits becomes the summary prefix length, all remaining bits set to zero

## Bidirectional Forwarding Detection (BFD)
Network protocol that detects link failures within milliseconds
- Less overhead: BFD packets are processed by interface modules or line cards
- BFD informs protocol when failure, protocol removes neighbor adjacency (OSPF, BGP, EIGRP, HSRP, MPLS LDP)
- Detection time = negotiated transmit interval × multiplier / typical 50 ms × 3 = 150 ms

![[Attachments/Networking/Routing Fundamentals/Routing Fundamentals-img-20260825-022250.png]]

### Modes
**Asynchronous Mode**
Similar to Hello packets / Continuously sends BFD control packets, failure when some are not received

**Echo Mode**
Adjunct to asynchronous mode, not a replacement / requires an asynchronous session to be up first
- Sends packets that neighbors loop back through their forwarding path without processing for faster detection
- Enabled by default on Cisco IOS XE / control packets drop to a slow rate while echo handles detection
- Does not work with uRPF on the same interface

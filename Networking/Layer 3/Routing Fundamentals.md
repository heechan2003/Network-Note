---
type: concept
domain: networking
status: reviewed
---

# Routing Fundamentals
Determines end-to-end path via routing algorithms and protocols, building the forwarding table
- **Forwarding**: Local action at the router, moves packets to output link using table
- **Default Route**: Least specific route possible 0.0.0.0/0 / Often used to direct traffic to the internet
- **Longest Prefix Matching**: Router receives IP packet, uses destination IP address to decide which interface or next-hop the packet should go to

Cisco IOS commands: [[Networking/Cisco IOS/Commands/Routing (Cisco IOS)|Routing (Cisco IOS)]]

## Dynamic Routing
![[Attachments/Networking/Routing Fundamentals/Exported image 20260724103352-0.png|ADVERTISEMENT You can reach 192.168.4.024 via me. ...]]
- Advertise routes to other routers
- Exchange routes with peers or neighbors; only some routing protocols form an explicit adjacency state
- Router removes invalid routes
- The router selects the best eligible route according to protocol rules and local policy, then installs it in the routing table
- Route to /32: host route
- Route to network/netmask: network route
 
### Routing Protocol Types
| Protocol or Category                                 | Scope or Type                                                                                 |
| ---------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| **IGP (Interior Gateway)**                           | Used to share routes within a single AS                                                       |
| - RIP (Routing Information)                          | Distance Vector                                                                               |
| - EIGRP (Enhanced Interior Gateway Routing)          | Advanced distance vector                                                                      |
| - OSPF (Open Shortest Path First)                    | Link State                                                                                    |
| - IS-IS (Intermediate System to Intermediate System) | Link State                                                                                    |
| **EGP (Exterior Gateway)**                           | Share routes between different AS                                                             |
| - BGP (Border Gateway)                               | Path-vector protocol whose route selection is driven by configured policy and path attributes |
### Metric
Value of the routes to determine which is best  
Used to compare routes learned via the same routing protocol
 
**ECMP (Equal-Cost Multipath):** Install and distribute traffic across multiple
eligible paths with equal routing preference and metric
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
Imports eligible routes from one routing source into another routing protocol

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
- BFD informs protocol when failure, protocol removes neighbor adjacency 
  (OSPF, BGP, EIGRP, HSRP, MPLS LDP)
- Typical Configuration: 50ms intervals with multiplier of 3 = 150ms failure detection

![[Routing Fundamentals-img-20260825-022250.png]]

### Mode
**Asynchronous Mode (Cisco supported)**
Similar to Hello packets / Continuously sends BFD control packets, failure when some are not received

**Echo Mode**
Sends packets that neighbors return without processing for faster detection

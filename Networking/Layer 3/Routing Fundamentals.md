---
type: concept
domain: networking
status: imported
---

# Routing Fundamentals

Determines end-to-end path via routing algorithms and protocols, building the forwarding table

- **Forwarding**: Local action at the router, moves packets to output link using table
 
## Default Gateway(Router)

Default Route: Least specific route possible 0.0.0.0/0

- Often used to direct traffic to the internet
 
## Autonomous Systems (AS)

One or more IP networks under common administration with a coherent routing
policy.
Internet is network of ASes (ISPs, universities, companies)
 
ISPs control

- Which path outgoing traffic uses
- Which traffic they allow IN
- How they balance loads across links
 
## Longest Prefix Match

Router receives IP packet, uses destination IP address to decide which interface or next-hop the packet should go to

## Dynamic Routing

![[Attachments/Networking/Routing Fundamentals/Exported image 20260724103352-0.png|ADVERTISEMENT You can reach 192.168.4.024 via me. ...]]

- Advertise routes to other routers
- Exchange routes with peers or neighbors; only some routing protocols form an
  explicit adjacency state
- Router removes invalid routes
- The router selects the best eligible route according to protocol rules and
  local policy, then installs it in the routing table
- Route to /32: host route
- Route to network/netmask: network route
 
### Routing Protocol Types

|   |   |
|---|---|
|**IGP (Interior Gateway)**|Used to share routes within a single AS|
|- RIP (Routing Information)|Distance Vector|
|- EIGRP (Enhanced Interior Gateway Routing)|Advanced distance vector|
|- OSPF (Open Shortest Path First)|Link State|
|- IS-IS (Intermediate System to Intermediate System)|Link State|
|**EGP (Exterior Gateway)**|Share routes between different AS|
|- BGP (Border Gateway)|Path-vector protocol whose route selection is driven by configured policy and path attributes|
 
### Metric

Value of the routes to determine which is best  
Used to compare routes learned via the same routing protocol
 
**ECMP (Equal-Cost Multipath):** Install and distribute traffic across multiple
eligible paths with equal routing preference and metric.
 ![[Attachments/Networking/Routing Fundamentals/Exported image 20260724103354-1.png|IGP Metric Explanation Each router in the path cou...]]  

### AD (Administrative Distance)

On Cisco IOS, administrative distance selects between otherwise competing
routes learned from different sources.

- Lower AD is preferred. It is a local vendor-defined preference, not an
  objective security or trustworthiness rating.
 ![[Attachments/Networking/Routing Fundamentals/Exported image 20260724103356-2.png|Route protocoltype AD Route protocoltype AD Direct...]]  

### Floating Static Route

Change AD of a static route, less preferred than the routes learned by dynamic routing protocol to the same destination. (AD higher than the routing Protocol's AD)

- Route will be inactive unless the route learned by the dynamic routing protocol is removed

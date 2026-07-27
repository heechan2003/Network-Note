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

Region of a network under a single administrative entity.  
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
- Form Adjacencies / neighbor relationships / neighborships
- Router removes invalid routes
- Router determines superior route using 'metric' of the route and adds to routing table
- Route to /32: host route
- Route to network/netmask: network route
 
### Routing Protocol Types

|   |   |
|---|---|
|**IGP (Interior Gateway)**|Used to share routes within a single AS|
|- RIP (Routing Information)|Distance Vector|
|- EIGRP (Enhanced Interior Gateway Routing)|Distance Vector|
|- OSPF (Open Shortest Path First)|Link State|
|- IS-IS (Intermediate System to Intermediate System)|Link State|
|**EGP (Exterior Gateway)**|Share routes between different AS|
|- BGP (Border Gateway)|Path Vector, based on business agreements, policies, path lengths and etc|
 
### Metric

Value of the routes to determine which is best  
Used to compare routes learned via the same routing protocol
 
**ECMP (Equal Co**st Multi-path): Load-balance over two routes if two routes have the same metric
 ![[Attachments/Networking/Routing Fundamentals/Exported image 20260724103354-1.png|IGP Metric Explanation Each router in the path cou...]]  

### AD (Administrative Distance)

Determine which Routing Protocol is preferred

- Lower AD is preferred, indicates that the routing protocol is considered more trustworthy
 ![[Attachments/Networking/Routing Fundamentals/Exported image 20260724103356-2.png|Route protocoltype AD Route protocoltype AD Direct...]]  

### Floating Static Route

Change AD of a static route, less preferred than the routes learned by dynamic routing protocol to the same destination. (AD higher than the routing Protocol's AD)

- Route will be inactive unless the route learned by the dynamic routing protocol is removed

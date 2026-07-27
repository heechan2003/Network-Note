---
type: concept
domain: networking
status: imported
aliases:
  - EIGRP
  - Enhanced Interior Gateway Routing Protocol
---

Tuesday, December 23, 2025  
1:34 PM

# Enhanced Interior Gateway Routing Protocol (EIGRP)

advanced / hybrid distance vector routing protocol

- multicast address 224.0.0.10
- unequal-cost load-balancing / ECMP (Equal Cost Multi-path, traffic shared only on paths with same cost) load-balancing by default
    - Performed only over feasible successor routes
- AS number must match between routers

|   |   |
|---|---|
|Feasible Distance|The router's metric value to the router's destination|
|Reported Distance (Advertised Distance)|Neighbor's metric value to the route's destination|
|Successor|Route with the lowest metric to the destination (the best route)|
|Feasible Successor|Alternate route to the destination that meets feasibility condition (Reported distance is lower than successor route's feasible distance|
 
## Metric Calculation

Bandwidth of the slowest link + delay of all links
 
## K-Values

K-Values must match between routers

|   |   |
|---|---|
|K-Value|Default|
|K1 (Bandwidth)|1|
|K2 (Load)|0|
|K3 (Delay)|1|
|K4 (Reliability)|0|
|K5 (Reliability)|0|

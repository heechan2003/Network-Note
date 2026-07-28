---
type: concept
domain: networking
status: reviewed
aliases:
  - EIGRP
  - Enhanced Interior Gateway Routing Protocol
---

Tuesday, December 23, 2025  
1:34 PM

# Enhanced Interior Gateway Routing Protocol (EIGRP)

An advanced distance-vector interior gateway protocol.

- multicast address 224.0.0.10
- Equal-cost multipath can install multiple successor routes by default
- Unequal-cost load balancing can be enabled with `variance`; additional paths
  must satisfy the feasibility condition
- AS number must match between routers

|   |   |
|---|---|
|Feasible Distance|The router's metric value to the router's destination|
|Reported Distance (Advertised Distance)|Neighbor's metric value to the route's destination|
|Successor|Route with the lowest metric to the destination (the best route)|
|Feasible Successor|An alternate route whose reported distance is lower than the current successor's feasible distance|
 
## Metric Calculation

With classic default K-values, the composite metric uses the minimum configured
bandwidth along the path and the sum of configured interface delays, scaled by
the EIGRP metric formula. It is not a direct addition of raw bandwidth and
delay. Wide metrics extend the calculation on newer implementations.
 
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

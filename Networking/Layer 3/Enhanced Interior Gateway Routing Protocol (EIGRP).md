---
type: concept
domain: networking
status: reviewed
aliases:
  - EIGRP
  - Enhanced Interior Gateway Routing Protocol
commands:
  - "[[Networking/Cisco IOS/Commands/EIGRP (Cisco IOS)|EIGRP (Cisco IOS)]]"
---

# Enhanced Interior Gateway Routing Protocol (EIGRP)
An advanced distance-vector interior gateway protocol
![[Enhanced Interior Gateway Routing Protocol (EIGRP)-img-20260825-152558.png]]

## Packets
EIGRP uses Reliable Transport Protocol (RTP) to deliver packets between neighbors
- Reliable (packets are acknowledged) and ordered
- Update, Query, and Reply (including SIA Query/Reply variants) are sent reliably; Hello, ACK, and Request are not
- IP Protocol 88 / Multicast address 224.0.0.10

| Packets | Function                                                                                                        |
| ------- | --------------------------------------------------------------------------------------------------------------- |
| Hello   | Used for Neighbor Discovery, Recovery / Includes K-Values (Must match between neighbors) / Multicast or Unicast |
| Update  | Exchange routing information / Full = Unicast / Partial = Multicast                                             |
| Query   | Asks neighbors for a route when the successor is lost and no feasible successor exists / Multicast              |
| Request | Obsolete / Used when EIGRP router lost information and doesn't have backup path                                 |
| Reply   | Response to query                                                                                               |
| ACK     | Acknowledge the receipt of update, query and reply / Unicast                                                    |
### Adjacency
Hello Packets exchanged both ways before adjacency is established
Initial Updates exchanged as part of adjacency initialization
- AS number / K values / primary address in subnet must match between routers
- Hello and Hold intervals does not have to match / Each router advertises its hold time in Hello packets, neighbor determine how long sender remains valid
- Changing the hello interval does not adjust the hold time automatically / set both
- Split horizon: Router does not advertise a route back out the same interface which it learned it

**Neighbor table**
each adjacent peer with its interface, hold time, and RTP state for reliable delivery (SRTT, RTO, sequence numbers)

**Default Timers**

| Link type                                         | Hello | Hold  |
| ------------------------------------------------- | ----- | ----- |
| Broadcast, point-to-point, NBMA faster than T1    | 5 s   | 15 s  |
| NBMA at T1 (1.544 Mbps) or slower                 | 60 s  | 180 s |

## Topology Table
Every destination advertised by every neighbor (each path's metrics and DUAL state)
![[Enhanced Interior Gateway Routing Protocol (EIGRP)-img-20260825-154942.png]]

| Term                                    | Definition                                                                                                  |
| --------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| Feasible Distance                       | Lowest known total distance to the destination (since route last went from Active to Passive)               |
| Reported Distance (Advertised Distance) | Neighbor's metric value to the route's destination                                                          |
| Successor                               | Route with the lowest metric to the destination (the best route)                                            |
| Feasible Successor                      | Alternate route whose reported distance is lower than the route's feasible distance (feasibility condition) |

### Diffusing Update Algorithm (DUAL)
EIGRP's loop-free path-selection and convergence algorithm
- Selects the successor and feasible successors using the feasibility condition
- If the successor fails and a feasible successor exists: DUAL installs it immediately without querying neighbors
- If none exists, coordinates queries and replies through affected part of the network

| State                 | Meaning                                                                                                |
| --------------------- | ------------------------------------------------------------------------------------------------------ |
| Passive               | Stable route with a usable successor                                                                   |
| Active                | No feasible successor exists, so DUAL sends Queries and waits for Replies before selecting a new route |
| Stuck In Active (SIA) | A route remains Active because a required Reply was not received in time                               |

SIA-Query and SIA-Reply: keep a slow neighbor from being reset
- With no Reply after half the active timer (about 90 seconds of the default 3 minutes) the router sends an SIA-Query
- neighbor still waiting on its own downstream queries answers with an SIA-Reply and the adjacency is kept (no answer means the neighbor is reset)

## Metric
Default Static Values:
- Bandwidth: Bandwidth on the interface
- Delay: Reflects time taken for packet to cross the link

Dynamic Values:
- Load: Packet rate and bandwidth on the interface / change over time
- Reliability: Reliability at 255/255 is 100% / value decrease with issue

### K-Value
Values to scale numbers in metric calculation
- must match between routers

| K-Value          | Default |
| ---------------- | ------- |
| K1 (Bandwidth)   | 1       |
| K2 (Load)        | 0       |
| K3 (Delay)       | 1       |
| K4 (Reliability) | 0       |
| K5 (Reliability) | 0       |
### Calculation
![[Enhanced Interior Gateway Routing Protocol (EIGRP)-img-20260825-213452.png]]
`Metric = [K1*bandwidth(slowest link on path) + ((K2*bandwidth)/(256-load))+K3*delay (sum of delays on path)]`
- If K5 is not equal to 0: `Metric = Metric*[K5/(reliability+K4)]`

**Classic Metric**: 32-bit
`Classic Metric = 256 * (scaled bandwidth + scaled delay)`
- `Scaled Bandwidth = 10^7 / bandwidth`
- `Scaled Delay = total delay / 10`

**Wide Metric**: 64-bit / better precision and scaling / K6: jitter, energy..
`Wide Metric = Minimum Throughput + Total Latency`
- `Minimum Throughput = (10^7 * 65536) / bandwidth`
- `Total Latency = (delay * 65536) / 10`

### Load Balancing
EIGRP normally load shares across equal-cost successor paths
- allows eligible feasible successors with a metric less than or equal to the successor feasible distance multiplied by the variance value to also be installed

**variance**
Share traffic between successors and feasible successors in a proportional way
- A route must first meet the feasibility condition
- `Feasible Succesor FD ≤ Successor FD * variance`
- `variance 1` retains equal-cost load balancing
- `traffic-share balanced`: (default) traffic is distributed in inverse proportion to path metric
	- lower-metric path carries a larger share than a higher-metric path
- The number of installed paths is limited by `maximum-paths`

## Stub Routing
Prevents Stub routers (routers not expected to be used as transit path) from receiving query packets from their neighbors
- Reduces query traffic
- Prevent Stuck in Active problem

**Process**
1. EIGRP stub router advertises its stub status during EIGRP hello process
2. Neighbors receive and mark router as stub in topology table
3. Hub loses a route, check router's stub status, skips sending queries to stub
4. The stub router continues to receive all routes from neighbors and maintain complete routing table / limits routes that are advertised

### Stub Options
Limit what route is advertised by stub router
- Default: Connected + Summary

| Stub Option   | What the stub advertises                            |
| ------------- | --------------------------------------------------- |
| Connected     | Directly connected networks                         |
| Summary       | Summary routes                                      |
| Receive-only  | Not advertise any network                           |
| Static        | Redistributed static routes                         |
| Redistributed | Redistributed routes                                |
| Leak-map      | Selectively allows specific routes to be advertised |

## Summarization
Manual summary configured per outgoing interface
- Advertises the aggregate and suppresses matching component routes on that interface (a leak map can let selected components through)
- Advertised only while at least one component route exists
- Summarizing router installs a discard route to Null0 (AD 5) for the summary to prevent routing loops

**Query Boundary**
Neighbors beyond the summary know only the aggregate
- A query for a failed component reaches them, they have no entry for it, and they reply unreachable immediately instead of propagating it
- Shrinks the query domain like stub routing / reduces SIA risk

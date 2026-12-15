---
type: concept
domain: networking
status: reviewed
aliases:
  - QoS
sources:
  - https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9300/software/release/17-12/configuration_guide/qos/b_1712_qos_9300_cg/configuring_qos.html
commands:
  - "[[Networking/Cisco IOS/Commands/QoS (Cisco IOS)|QoS (Cisco IOS)]]"
---

# Quality of Service (QoS)
Set of tools used by network devices to apply different treatment to different packets
![[Quality of Service (QoS)-img-20260912-233531.png]]
Congestion is not only bandwidth problem
- Also happens when High-bandwidth LANs funneled through slower or shared links
- Real-time voice/video can't tolerate retransmission like TCP

## Characteristics
### Bandwidth
Overall capacity of the link, measured in bits per second / capacity of the wire
- QoS reserve certain amount of link's bandwidth for specific kind of traffic
 
### Latency / Delay
End-to-end delay

![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140731-0.png|oneway delay PH1 PH2 twoway delay]]
One-way Delay: Amount of time it takes for traffic to go from src to dest  
Two-way / Round-Trip Delay: Amount of time it takes for traffic to go from src to dest and return
- Propagation delay: Time for a signal to traverse the medium, at a fraction of the speed of light determined by that medium
- Transmission Delay: Time require to push packet to the wire / depends on speed of interface
- Queueing Delay: Time a packet waits in the router buffer
- Processing Delay: Time router to inspect the packet header and determine route
 
### Jitter
Variation in one-way delay between packets sent by the same application
- How unstable the delay is
- e.g. IP phones have a jitter buffer to provide a fixed delay to audio packets
 
### Loss
% of packets sent that do not reach their dest (95 packets sent out 100 = 5% Loss)
- Can be cause by faulty cables, device's packet queues getting full

## Traffic Type
### Batch Application
Non-interactive, no user waiting on a live, turn-by-turn exchange (e.g. downloading a file)
- Bandwidth is relevant, delay/jitter/loss doesn't matter as much

### Interactive Application
Interactive, types command, wait, see the response
- Lower bandwidth demand, sensitive to delay and loss

### Voice / Video Application
Sensitive to delay, jitter, loss simultaneously

**Voice**
Guideline: One-way delay < 150ms / Jitter < 30ms / Loss < 1%
- PSTN: Public Switched Telephone Network
- POTS: Plain Old Telephone Service
- VoIP: Voice over IP

**Video**
Requires more bandwidth than voice
Guideline: One-way delay < 200 - 400ms / Jitter < 30 - 50ms / Loss < 0.1 - 1%

## QoS Models
### Best Effort
No QoS applied, default, single FIFO

### IntServ (Integrated Services)
Per-flow signaling that reserves guaranteed bandwidth/delay before sending
- Resource Reservation: Signals network and requests certain bandwidth, delay required for a flow
	- RSVP path message: Passed along route toward destination / router forwards when reservation is guaranteed
	- RSVP resv message: Replied when destination is reached
- Admission Control: Permit or Deny certain reservation
- Difficult to scale / Mostly used for MPLS traffic currently

### DiffServ (Differentiated Services)
Hop-by-hop classification using IP ToS Byte, no signaling per-flow state treating packet by class
- Per-hop behavior (PHB): queuing, scheduling, and dropping each hop picks it from the marking alone
- Configured end-to-end on each hop
- Modern QoS Deployment (e.g. MQC configurations)

## Queuing / Congestion Management
When an output cannot transmit immediately packets wait in one or more queues
- FIFO (First In First Out): One queue, everyone wait in line
- Transmit ring (Tx-ring): hardware queue on the physical interface, always FIFO
	- Configured queuing (CBWFQ, LLQ) activates only when the Tx-ring is full (congestion) and deactivates when it drains
	- Without congestion, packets go straight to the Tx-ring and configured queues are unused

### Round Robin
Packets are taken from each queue in order cyclically  
- Not ideal for voice/video traffic

**Weighted**
Give preference to high priority queues

**Class-Based Weighted Fair Queuing (CBWFQ)**
Weighted, round-robin schedular while guaranteeing each queue a certain percentage of the interface's bandwidth during congestion
![[Quality of Service (QoS)-img-20260912-215353.png]]

**Low Latency Queueing (LLQ)**
Designates one (or more) queues as strict priority queues: forwarded immediately and all other queues have to wait
![[Quality of Service (QoS)-img-20260912-215347.png]]
- Two priority levels exist: level 1 serviced before level 2

### Scheduler Order
1. Priority level 1 queue, until empty
2. Priority level 2 queue, until empty
3. Bandwidth-guaranteed (CBWFQ) queues, until their minimums are met
4. Remaining bandwidth split among queues by excess weight (default 1)

### Tail Drop
Default behavior of a full queue: newly arriving packets are dropped
- Applies to any queue that fills
	- Includes per-class CBWFQ queue, not only a single FIFO queue
- Not marking-aware: packets are dropped whatever their DSCP or CoS
	- Behavior that WRED replaces
![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140732-1.png|packet packet packet packet GO2 packet packet pack...]]

## QoS Classification
Organizes network traffic into network classes (Categories)
- ACL (Access Control List): Header Inspection / Layer 2, 3, 4
- NBAR (Network-Based Application Recognition): Payload Inspection / Cisco application classification using protocol inspection and other attributes
- A packet matching multiple classes in a policy-map only gets the first matching class's actions; order narrower classes before broader ones

## QoS Marking
Process of changing bits in packet/frame header to label its priority

### PCP (Priority Code Point) / CoS (Class of Service)
The three-bit PCP field in an 802.1Q tag carries a Layer 2 traffic-class marking
- dot1q header only available on trunk links and access links with a voice VLAN
- 3 bits = 8 possible values
![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140744-6.png|PCP value Traffic types 0 Best effort default 1 Ba...]]

### IP Type of Service (ToS) Byte
Layer 3 marking byte in the IPv4 header (Traffic Class in IPv6) / stays with the packet across routed hops unlike CoS
![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140745-7.png|ToS byte old IPP IP Precedence Defined for various...]]

**IP Precedence / 3 bits**

| IP Precedence Value | Traffic Class                                                           |
| ------------------- | ----------------------------------------------------------------------- |
| 6, 7                | network control traffic (ie. OSPF message between routers)              |
| 5                   | voice                                                                   |
| 4                   | video                                                                   |
| 3                   | voice signalling                                                        |
| 1                   | scavenger: less-than-best-effort, served only after every other traffic |
| 0                   | best effort                                                             |

**DSCP (Differentiated Services CodePoint) / 6 bits**

| DSCP Per-Hop Behavior     | Use and Encoding                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| ------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Default Forwarding (DF)   | best effort traffic  <br>000000 / DSCP 0                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| Expedited Forwarding (EF) | Used for Queueing and Policing<br>Minimum loss / latency / jitter traffic (usually voice)<br>Sent before all other queues<br>101110 / DSCP 46                                                                                                                                                                                                                                                                                                                                                                  |
| Assured Forwarding (AF)   | Used for Queueing and Congestion Avoidance<br>12 code points in four forwarding classes, each with three drop-precedence values<br>AF class packets are forwarded independently<br>![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140747-8.png]]<br>![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140749-9.png]]<br><br>Decimal DSCP for `AFxy`: `8x + 2y`<br>![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140750-10.png]] |
| Class Selector (CS)       | A set of 8 standard value / backward compatibility with IPP<br>![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140752-11.png]]                                                                                                                                                                                                                                                                                                                                                       |
 
### Trust Boundaries
Policy boundary where the network decides whether to preserve an incoming QoS
marking or reclassify/remark the traffic
- Trusted: The policy may preserve the marking
- Not trusted: The policy derives or rewrites the marking from trusted attributes
- Done via configuration on the switch port connected to the phone

**Port Trust State**
Which incoming marking field an ingress port accepts as the packet's QoS value
- untrusted fields are ignored or rewritten
- Catalyst 9000 (IOS XE): ports trust DSCP by default / fall back to CoS for pure Layer 2 frames
- Markings are kept unless an ingress policy changes them

![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140753-12.png|Trust Boundary EF EF CoS5 CoS5 PC1 PH1 SW1 R1 R2 P...]]
IP Phone marking (Trusted) not changed, PC marking (Not Trusted) changed

### Table Map
Converts one marking field into another value by value (e.g. CoS value into a DSCP value)
- Translates markings across a domain boundary (e.g. L2 CoS domain to L3 DSCP domain) at a trust boundary
- Devices already have a default mapping between fields / table-map overrides this default
- Catalyst 9000: table map in an ingress policy changes the port's trust to the map's from-field
	- CoS-to-DSCP map: DSCP is rebuilt from CoS (host's own DSCP marking is no longer honored)

### QoS Group
Internal-only marking carried in the device's packet structure
- not in any header / never leaves the device
- Used when the original marking would not be visible on egress (e.g. after encapsulation)

## Shaping / Policing
### Committed Information Rate (CIR)
![[Quality of Service (QoS)-img-20260913-000453.png]]
Long-term average bitrate a shaper / policer enforces
- measured in bits per second
- `CIR (64000bps) = Bc (8000b) / Tc (0.125s)`
	- Bc (Committed Burst): bits permitted to send within each interval
		- IOS usually has them in bytes (multiply bits by 8 for calculation)
	- Tc (Time Interval): interval length in seconds, 125 ms (0.125s) by default on Cisco platforms
		- 1000ms = 1s
		- Be (Excess Burst Size): Extra Burst allowance in bits / Built from unused capacity that accumulated while traffic was running below CIR
- `PIR (128000bps) = (Bc (8000b) + Be (8000b)) / Tc (0.125s)`
	- Single-rate view: Be comes from unused Bc tokens
	- Two-rate policer (trTCM): Configures PIR directly and fills its own bucket
- Token bucket: tokens accumulate at the CIR rate up to Bc per Tc / a packet can be sent only while tokens are available

### Policing
Drop exceeding traffic to limit bitrate
- CIR determined under traffic contract between ISP
- Allow packet / Drop packet / Remark packet with different DSCP, IPP values

**Packet Categories**
Exceed/violate actions are default to drop (often reconfigured to remark)
- Conforming (Green): Packet falls within traffic contract
- Exceeding (Yellow): Packet is using excess burst capability
- Violating (Red): Packet is out of traffic contract rate

**Markdown**
Remark AF traffic to a higher drop precedence instead of dropping it
- Conform keeps AFx1 / exceed -> AFx2 / violate -> AFx3 (class `x` unchanged)
- Only effective if downstream queues run DSCP-based WRED
	- dropping AFx3 before AFx2 before AFx1
	- tail drop or precedence-based WRED: AFx1–x3 look identical (same IPP)

**Single-Rate, Two-Color**
One bucket filled at CIR, up to Bc
- Enough tokens = conform, otherwise exceed / No violate

**Single-Rate, Three-Color (srTCM)**
Two buckets, both filled from CIR
- Bc, plus a Be bucket that only fills from Bc's overflow
- Enough in Bc = conform, enough in Be = exceed, neither = violate

**Two-Rate, Three-Color (trTCM)**
Two independent buckets at two rates
- Be fills at PIR (Peak Information Rate), Bc fills at CIR
- No tokens in Be = violate, else check Bc for conform/exceed
- Conform takes tokens from both buckets, exceed only from Be: PIR caps conform + exceed traffic, CIR caps conform only

### Shaping
Buffer traffic to certain bitrate
- Shape outgoing traffic towards ISP instead of waiting ISP policer to drop traffic
- Prevent Egress blocking: High-speed interface to low-speed interface might cause packet loss in outgoing queue

**Operation**
Shaping buffers traffic once tokens run out and releases it at CIR to smooth the rate
- Trades Loss for Delay/Jitter
- Output is released in per-Tc bursts (up to Bc bits), not a smooth stream
	- Baseline delay ~1 Tc / grows further if traffic stays above CIR across multiple intervals
	- The burst/idle pattern itself is a jitter source
- Smaller Bc = smaller Tc = Smoother Output: less jitter, more scheduling overhead
- When source has been idle, allows larger burst in one interval (Bc + Be)
- Voice/video is typically kept in an LLQ class nested inside the shaper to bypass this queue

**Hierarchical QoS**
 Child policy nested inside a shaper's class (parent policy) handles queuing/scheduling within the shaped rate
- Child policy's `bandwidth percent` is calculated from the parent's shaped rate
- Parent policy is the one attached to the interface

## Congestion Avoidance
Drops packets before the queue fills
- [[Networking/Transport/Transmission Control Protocol (TCP)#TCP Congestion Control|TCP's congestion control]] reduces the sending window on a few flows at a time avoiding tail drop and [[Networking/Transport/Transmission Control Protocol (TCP)#Congestion Collapse|TCP Global Synchronization]]

### Random Early Detection (RED)
Monitors average queue depth and probabilistically drops packets based on threshold
- Below minimum threshold: no drop
- Between minimum and maximum threshold: drop probability rises as average queue depth grows
- Above maximum threshold: drop all arriving packets (equivalent to tail drop)

### Weighted Random Early Detection (WRED)
Applies multiple RED profiles, each with its own minimum/maximum threshold and drop probability, selected by marking or traffic class
- Higher-priority markings get profiles with higher thresholds so they are dropped later than lower-priority markings
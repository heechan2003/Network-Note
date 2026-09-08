---
type: concept
domain: networking
status: reviewed
aliases:
  - QoS
---

# Quality of Service (QoS)
Set of tools used by network devices to apply different treatment to different packets
- PSTN: Public Switched Telephone Network
- POTS: Plain Old Telephone Service
- VoIP: Voice over IP
 
## Managed Characteristics
### Bandwidth
Overall capacity of the link, measured in bits per second / capacity of the wire
- QoS reserve certain amount of link's bandwidth for specific kind of traffic
 
### Latency
End-to-end delay. It includes propagation, transmission, queueing, and
processing components rather than only physical path length.
 
**Delay**  
One-way Delay: Amount of time it takes for traffic to go from src to dest  
Two-way Delay: Amount of time it takes for traffic to go from src to dest and return

![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140731-0.png|oneway delay PH1 PH2 twoway delay]]
- Propagation delay: Time for a signal to traverse the medium, at a fraction of
  the speed of light determined by that medium
- Transmission Delay: Time require to push packet to the wire / depends on speed of interface
- Queueing Delay: Time a packet waits in the router buffer
- Processing Delay: Time router to inspect the packet header and determine route
 
**Jitter**  
Variation in one-way delay between packets sent by the same application
- How unstable is the delay
- e.g. IP phones have a jitter buffer to provide a fixed delay to audio packets
 
### Loss
% of packets sent that do not reach their dest
- Can be cause by faulty cables, device's packet queues getting full
 
### Voice Planning Targets
One-way latency around 150 ms or less is a common conversational-voice design
target. Acceptable jitter and packet loss depend on codec, concealment, jitter
buffer, application, and service objective; 30 ms jitter and 1% loss are useful
rules of thumb, not universal standards.
 
## Queuing
When an output cannot transmit immediately, packets wait in one or more queues.
FIFO is one possible discipline; class-based schedulers use several queues.
 
### Tail Drop
Newly arriving packets are dropped when a FIFO queue is full.

![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140732-1.png|packet packet packet packet GO2 packet packet pack...]]
- Leads to **TCP Global Synchronization**: Tail drops, TCP hosts traffic sending window is reduced and slowed, All hosts increase at the same rate causing congestion again, repeats

![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140734-2.png|Network Global TCP window Network Global TCP windo...]]

**Tail Drop Solution**

|Avoidance Mechanism|Behavior|
|---|---|
|Random Early Detection (RED)|Probabilistically drops or marks packets as average queue depth grows, before the queue is full|
|Weighted Random Early Detection (WRED)|Uses different RED profiles based on markings or traffic class|
 
### Queueing / Congestion Management
|Queueing or Rate-Control Method|Behavior|
|---|---|
|Round Robin|Packets are taken from each queue in order cyclically  <br>Not ideal for voice/video traffic|
|Weighted|More data is taken from high priority queues|
|CBWFQ (Class-Based Weighted Fair Queuing)|Weighted, round-robin schedular while guaranteeing each queue a certain percentage of the interface's bandwidth during congestion<br><br>![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140736-3.png]]|
|LLQ (Low Latency Queuing)|Designates one (or more) queues as strict priority queues<br><br>![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140737-4.png]]|
|Shaping|Buffers traffic in a queue if the traffic rate goes over the configured rate|
|Policing|Drops traffic if a traffic rate goes over the configured rate|
 
## Classification
Organizes network traffic into network classes (Categories)
- ACL (Access Control List)
- NBAR (Network-Based Application Recognition): Cisco application
  classification using protocol inspection and other attributes

### PCP (Priority Code Point) / CoS (Class of Service)
The three-bit PCP field in an 802.1Q tag carries a Layer 2 traffic-class
marking.

![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140739-5.png|Ethernet Header 802.1Q tag format 16 bits 3 1 12 b...]]
- dot1q header therefore only available on trunk links and access links with a voice VLAN

3 bits = 8 possible values

![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140744-6.png|PCP value Traffic types 0 Best effort default 1 Ba...]]

### IP ToS Byte
![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140745-7.png|ToS byte old IPP IP Precedence Defined for various...]]

**IP Precedence / 3 bits**

|IP Precedence Value|Traffic Class|
|---|---|
|6, 7|network control traffic (ie. OSPF message between routers)|
|5|voice|
|4|video|
|3|voice signalling|
|0|best effort|
 
**DSCP (Differentiated Services CodePoint) / 6 bits**

|DSCP Per-Hop Behavior|Use and Encoding|
|---|---|
|Default Forwarding (DF)|best effort traffic  <br>000000 / DSCP 0|
|Expedited Forwarding (EF)|low loss / latency / jitter traffic (usually voice)  <br>Voice Traffic  <br>101110 / DSCP 46|
|Assured Forwarding (AF)|12 codepoints in four forwarding classes, each with three drop-precedence values. A higher drop-precedence number means the packet is more eligible for drop within that AF class.<br><br>![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140747-8.png]]<br><br>![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140749-9.png]]<br><br>Decimal DSCP for `AFxy`: `8x + 2y`<br><br>![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140750-10.png]]|
|Class Selector (CS)|A set of 8 standard value, provides backward compatibility with IPP<br><br>![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140752-11.png]]|
 
### Trust Boundaries
Policy boundary where the network decides whether to preserve an incoming QoS
marking or reclassify/remark the traffic.
- Trusted: The policy may preserve the marking
- Not trusted: The policy derives or rewrites the marking from trusted
  attributes
- Done via configuration on the switch port connected to the phone

![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140753-12.png|Trust Boundary EF EF CoS5 CoS5 PC1 PH1 SW1 R1 R2 P...]]

IP Phone marking not changed, PC marking changed

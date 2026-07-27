---
type: concept
domain: networking
status: imported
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

Delay or waittime in a system / length of the wire
 
**Delay**  
One-way Delay: Amount of time it takes for traffic to go from src to dest  
Two-way Delay: Amount of time it takes for traffic to go from src to dest and return

![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140731-0.png|oneway delay PH1 PH2 twoway delay]]

- Propagation Delay: Time taken for signal to travel physically at the speed of light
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
 
### Decent Standard

One-way delay: 150ms or less  
Jitter: 30ms or less  
Loss: 1% or less
 
## Queuing

Received Messages \> Forwarded Messages / Messages are placed in a queue

- Forwarded in First in First Out (FIFO) manner
 
### Tail Drop

Last arrived packet is dropped when queue reaches treshold

![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140732-1.png|packet packet packet packet GO2 packet packet pack...]]

- Leads to **TCP Global Synchronization**: Tail drops, TCP hosts traffic sending window is reduced and slowed, All hosts increase at the same rate causing congestion again, repeats

![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140734-2.png|Network Global TCP window Network Global TCP windo...]]

**Tail Drop Solution**

|   |   |
|---|---|
|Random Early Detection (RED)|Random packets dropped when queue reaches treshold|
|Weighted Random Early Detection (WRED)|### Control which packets are dropped depending on traffic class|
 
### Queueing / Congestion Management

|   |   |
|---|---|
|Round Robin|Packets are taken from each queue in order cyclically  <br>Not ideal for voice/video traffic|
|Weighted|More data is taken from high priority queues|
|CBWFQ (Class-Based Weighted Fair Queuing)|Weighted, round-robin schedular while guaranteeing each queue a certain percentage of the interface's bandwidth during congestion<br><br>![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140736-3.png]]|
|LLQ (Low Latency Queuing)|Designates one (or more) queues as strict priority queues<br><br>![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140737-4.png]]|
|Shaping|Buffers traffic in a queue if the traffic rate goes over the configured rate|
|Policing|Drops traffic if a traffic rate goes over the configured rate|
 
## Classfication

Organizes network traffic into network classes (Categories)

- ACL (Access Control List)
- NBAR (Network Based Application Recongnition): Deep packet inspection

### PCP (Priority Code Point) / CoS (Class of Service)

### Field of 802.1Q tag (Ethernet header) used to identify high/low priority traffic

![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140739-5.png|Ethernet Header 802.1Q tag format 16 bits 3 1 12 b...]]

- dot1q header therefore only available on trunk links and access links with a voice VLAN

3 bits = 8 possible values

![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140744-6.png|PCP value Traffic types 0 Best effort default 1 Ba...]]

### IP ToS Byte

![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140745-7.png|ToS byte old IPP IP Precedence Defined for various...]]

**IP Precedence / 3 bits**

|   |   |
|---|---|
|6, 7|network control traffic (ie. OSPF message between routers)|
|5|voice|
|4|video|
|3|voice signalling|
|0|best effort|
 
**DSCP (Differentiated Services CodePoint) / 6 bits**

|   |   |
|---|---|
|Default Forwarding (DF)|best effort traffic  <br>000000 / DSCP 0|
|Expedited Forwarding (EF)|low loss / latency / jitter traffic (usually voice)  <br>Voice Traffic  <br>101110 / DSCP 46|
|Assured Forwarding (AF)|12 standard values / 4 classes, all packets in a class have the same priority. Three levels of precendence in each class (higher = more likely to drop)<br><br>![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140747-8.png]]<br><br>example<br><br>![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140749-9.png]]<br><br>// Formula to convert AF value to Decimal DSCP: 8X + 2Y<br><br>  <br>![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140750-10.png]]<br><br>AF2x: High Priority Data  <br>AF3x: Streaming Video  <br>AF4x: Interactive Video|
|Class Selector (CS)|A set of 8 standard value, provides backward compatibility with IPP<br><br>![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140752-11.png]]|
 
### Trust Boundaries

Security Checkpoint in a network where their QoS markings are trustd or not trusted

- trusted: device will forward the message without changing the markings
- not trusted: device will change the markings according to the configured policy
- Done via configuration on the switch port connected to the phone

![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140753-12.png|Trust Boundary EF EF CoS5 CoS5 PC1 PH1 SW1 R1 R2 P...]]

IP Phone marking not changed, PC marking changed

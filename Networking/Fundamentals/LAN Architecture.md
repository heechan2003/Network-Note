---
type: concept
domain: networking
status: reviewed
aliases:
  - LAN
  - Local Area Network (LAN)
  - Local Area Network
---

# LAN Architecture
A local area network connects devices within a limited site or campus
VLANs can divide one physical LAN into multiple Layer 2 broadcast domains

## Campus LAN Architecture
Hierarchical, Scalable Approach
- North-South Traffic

### 2 - Tier / Collapsed Layer
![[Attachments/Networking/Local Area Network (LAN)/Exported image 20260724103543-0.png|In a collapsed core design, the Distribution Layer...]]

**Access Layer**
Layer that end hosts connect to (PCs, printers, cameras, etc)
- Lots of switchports for end hosts to connect to
- QoS classification and marking are often applied at this network edge
- Access-layer security can include port security, DHCP snooping, and Dynamic ARP Inspection (DAI)
- Not ideal to span VLANs over multiple Access switches

**Distribution Layer** 
Aggregate connections from the Access Layer Switches
- Also called the aggregation layer
- Often provides the Layer 2 / Layer 3 boundary
- High throughput, Multiple redundant uplinks to access and core layer
- Access-lists, filter inter-VLAN traffic
- In a collapsed-core design, also connects to services such as WAN and Internet edges
 
### 3 - Tier
Large campus networks can add a distinct core layer so that distribution blocks do not require a growing full mesh of direct interconnections
- Access Layer, Distribution Layer, Core Layer
![[Attachments/Networking/Local Area Network (LAN)/Exported image 20260724103550-2.png|C1 C2 Access Layer Distribution Layer D1 D2 A1 A2 ...]]

**Core Layer**
Connects Distribution Layers together in large LAN networks / Backbone of network
- High bandwidth/throughput, Focused on speed (fast transport)
- High availability/redundancy
- No packet manipulation (access-lists, packet changes)
- Layer 3 Connections
- Designed to maintain continuous connectivity

![[LAN Architecture-img-20260909-145417.png]]
Switch Blocks: Two distribution layer switches with access switch layer beneath them

**Virtual Port Channels (vPC)**
Offers active-active uplinks from access layers to distribution layer switches
- Overcome limitation of STP / Uses all available bandwidth
- Single Pod through (Access-Distribution-Core) East-West traffic still goes through all three layers
![[LAN Architecture-img-20260909-154312.png]]

## Spine-Leaf Architecture (Data Center)
![[Attachments/Networking/Local Area Network (LAN)/Exported image 20260724103552-3.png|Spine Spine Spine Leaf Leaf Leaf Leaf WEST EAST II...]]
Offers high-bandwidth, low latency and non-blocking server-to-server connectivity for data centers that primarily have east-west traffic flows
- Applications in Data centers are deployed in distributed manner (across multiple physical servers)
- Can be both L2 and L3 / L2 uses Transparent Interconnection of Lots of Links (TRILL) or Shortest Path Bridging (SPB) instead of STP
- Leaf and Spine switch is not connected to other leaf or spine switch respectively
- Predictable Latency of the traffic between end devices
- Each server separated by same number of hops (two hops)
- More cabling requirements and limited number of hosts

### Spine Switch
Backbone of the network
- Every Spine switch is connected to every leaf switch
- Simple Upscaling: add a spine switch and connect all leaf switches
- Equal-cost paths are normally selected using a flow hash, not a random choice for every packet / Random otherwise so that traffic load is distributed

### Leaf Switch
- End hosts only connect to leaf switch
- Every Leaf switch is connected to every spine switch

## SOHO (Small Office Home Office)
Office of a small company, small home office with few devices
- A single home or small-office gateway often combines routing, switching, firewalling, and wireless access-point functions; a modem or optical network terminal may be integrated or separate
- WAN access may use cable, fiber, DSL, fixed wireless, or cellular service, depending on availability
- Multiple users share single broadband connection

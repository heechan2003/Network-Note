---
type: concept
domain: networking
status: imported
aliases:
  - LAN
---

# Local Area Network (LAN)

A local area network connects devices within a limited site or campus. VLANs
can divide one physical LAN into multiple Layer 2 broadcast domains.
 
## LAN Architecture / campus LAN

### 2 - Tier / Collapsed Layer

**Access Layer:** Layer that end hosts connect to (PCs, printers, cameras, etc)

- Lots of ports for end hosts to connect to
- QoS classification and marking are often applied at this network edge
- Access-layer security can include port security, DHCP snooping, and Dynamic
  ARP Inspection (DAI)
 
**Distribution Layer:** Aggregate connections from the Access Layer Switches

- Also called the aggregation layer
- Often provides the Layer 2/Layer 3 boundary
- In a collapsed-core design, also connects to services such as WAN and
  Internet edges

![[Attachments/Networking/Local Area Network (LAN)/Exported image 20260724103543-0.png|In a collapsed core design, the Distribution Layer...]]  

Large campus networks can add a distinct core layer so that distribution blocks
do not require a growing full mesh of direct interconnections.
 
### 3 - Tier

Access Layer, Distribution Layer  
**Core Layer:** Connects Distribution Layers together in large LAN networks

- Focused on speed (fast transport)
- Layer 3 Connections
- Designed to maintain continuous connectivity

![[Attachments/Networking/Local Area Network (LAN)/Exported image 20260724103546-1.png|Distribution Distribution Layer Distribution Layer...]]  
![[Attachments/Networking/Local Area Network (LAN)/Exported image 20260724103550-2.png|C1 C2 Access Layer Distribution Layer D1 D2 A1 A2 ...]]

**North-South Traffic**
 
### Spine-Leaf Architecture (Data Center)

Applications in Data centers are deployed in distributed manner (across multiple physical servers)

![[Attachments/Networking/Local Area Network (LAN)/Exported image 20260724103552-3.png|Spine Spine Spine Leaf Leaf Leaf Leaf WEST EAST II...]]

- Predictable Latency of the traffic between end devices
- Every Leaf switch is connected to every spine switch
- Every Spine switch is connected to every leaf switch
- Leaf and Spine switch is not connected to other leaf or spine switch respectively
- End hosts only connect to leaf switch
- Each server separated by same number of hops
- Equal-cost paths are normally selected using a flow hash, not a random choice
  for every packet
 
### SOHO (Small Office Home Office)

Office of a small company, small home office with few devices

- A single home or small-office gateway often combines routing, switching,
  firewalling, and wireless access-point functions; a modem or optical network
  terminal may be integrated or separate
- WAN access may use cable, fiber, DSL, fixed wireless, or cellular service,
  depending on availability
- Multiple users share single broadband connection

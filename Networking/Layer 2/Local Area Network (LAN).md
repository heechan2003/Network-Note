---
type: concept
domain: networking
status: imported
aliases:
  - LAN
---

# Local Area Network (LAN)

Devices in the same broadcast Domain
 
## LAN Architecture / campus LAN

### 2 - Tier / Collapsed Layer

**Access Layer:** Layer that end hosts connect to (PCs, printers, cameras, etc)

- Lots of ports for end hosts to connect to
- QoS marking is done in this layer
- Security Services like port security, DAI, etc are performed here
 
**Distribution Layer:** Aggregate connections from the Access Layer Switches

- Also called Aggeragation Layer
- Typically Border between Layer 2 and Layer 3
- Connects to services such as WAN, internet / In two tier design

![[Attachments/Networking/Local Area Network (LAN)/Exported image 20260724103543-0.png|In a collapsed core design, the Distribution Layer...]]  

### Large LAN netwokrs with multiple Distribution Layer switches / Number of required connections between distribution layers grows rapidly making it hard to scale
 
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
- Path taken is chosen randomly to balance the traffic load among the spine switches
 
### SOHO (Small Office Home Office)

Office of a small company, small home office with few devices

- Typically all networking functions are provided by a single device, home/wireless router
    - Serve as Router, Switch, Firewall, Wireless AP, Modem
- Broadband cable access preferred as WAN access technology
- Multiple users share single broadband connection

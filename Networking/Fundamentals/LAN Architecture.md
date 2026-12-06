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

## High Availability
Resilient network that keeps operating without interruption

### Network-Level Redundancy
Redundant devices and links at each layer
- Gateway redundancy with [[Networking/Layer 3/First Hop Redundancy Protocols|FHRPs]]
- Fast link-failure detection with BFD or UDLD
- Monitoring to catch capacity problems and faulty hardware before they cause outages

### System-Level Redundancy
Redundant components inside one device
- Dual route processors or supervisors, redundant power supplies and fans
- Hot-swappable (OIR) components replaced without reloading the device
- Route processor switchover handled by [[Networking/Fundamentals/Stateful Switchover (SSO)|SSO/NSF with GR or NSR]]

## 2 - Tier Campus LAN
Collapsed Layer
![[Attachments/Networking/Local Area Network (LAN)/Exported image 20260724103543-0.png|In a collapsed core design, the Distribution Layer...]]

### Access Layer
Layer that end hosts connect to (PCs, printers, cameras, etc)
- Lots of switchports for end hosts to connect to
- QoS classification and marking are often applied at this network edge
- Access-layer security can include port security, DHCP snooping, and Dynamic ARP Inspection (DAI)

**Layer 2 Access**
Access switches only switch frames
- Uplinks to distribution are 802.1Q trunks
- Default gateway is SVI on distribution switches redundant with an FHRP
- STP runs between access and distribution and blocks redundant uplinks
- Looped design: VLANs span multiple access switches
	- STP must block links to break the loop
- Loop-free design: Each VLAN stays on one access switch
	- no blocked links but VLANs cannot span access switches

**Layer 3 Access (Routed Access)**
Access switches route
- Default gateway is SVI on the access switch itself
- Uplinks to distribution are routed point-to-point links running IGP
- No STP on uplinks and no FHRP needed
- All uplinks forward at once with ECMP
	- failover is routing convergence, faster than STP
- Each VLAN is confined to one access switch

**Simplified Campus Design**
![[LAN Architecture-img-20261123-180646.png]]
Distribution (or any block) switches run as one logical switch with [[Networking/Layer 2/Network Switch (Bridge)#Switch Stacking|StackWise Virtual or a stack]] (VSS on older platforms)
- Each access switch uplinks with one MEC / cross-stack EtherChannel to all physical members
- Loop-free logical topology: STP blocks nothing, all uplinks forward
- One logical gateway: no FHRP needed

### Distribution Layer 
Aggregate connections from the Access Layer Switches
- Also called the aggregation layer
- Often provides the Layer 2 / Layer 3 boundary
- High throughput, Multiple redundant uplinks to access and core layer
- Access-lists, filter inter-VLAN traffic
- In a collapsed-core design, also connects to services such as WAN and Internet edges
	- WAN edge: remote sites and data centers (cloud providers over dedicated interconnections)
	- Internet edge: Internet access, remote VPN, cloud connectivity without dedicated interconnection

## 3 - Tier Campus LAN
Large campus networks can add a distinct core layer so that distribution blocks do not require a growing full mesh of direct interconnections
- Access Layer, Distribution Layer, Core Layer
![[Attachments/Networking/Local Area Network (LAN)/Exported image 20260724103550-2.png|C1 C2 Access Layer Distribution Layer D1 D2 A1 A2 ...]]

### Core Layer
Connects Distribution Layers together in large LAN networks / Backbone of network
- High bandwidth/throughput, Focused on speed (fast transport)
- High availability/redundancy
- No packet manipulation (access-lists, packet changes)
- Layer 3 Connections
- Designed to maintain continuous connectivity

![[LAN Architecture-img-20260909-145417.png]]
Switch Block (Building block): Two distribution layer switches with access switch layer beneath them

### Virtual Port Channels (vPC)
Offers active-active uplinks from access layers to distribution layer switches
- Overcome limitation of STP / Uses all available bandwidth
- A vPC domain is exactly two peer switches: an access switch has at most two active uplinks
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

### TOR (Top of Rack)
![[LAN Architecture-img-20261002-223121.png]]
Switches mounted at the top of each server rack
- Each servers are located below and connects to both ToR switches
- In spine-leaf ToR switches are the leaf switches and uplink to the spines
- Cabling stays inside the rack: only the ToR uplinks leave the rack
- Many switches to buy and manage: ports go unused when a rack holds few servers

### EOR (End of Row)
![[LAN Architecture-img-20261002-223135.png]]
Switches placed in a separate rack at the end of a row
- Every server cables directly to the EoR switches
- Fewer switches: better port utilization
- Long cable runs from every server rack to the EoR rack

## SOHO (Small Office Home Office)
Office of a small company, small home office with few devices
- A single home or small-office gateway often combines routing, switching, firewalling, and wireless access-point functions; a modem or optical network terminal may be integrated or separate
- WAN access may use cable, fiber, DSL, fixed wireless, or cellular service, depending on availability
- Multiple users share single broadband connection

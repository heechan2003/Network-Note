---
type: concept
domain: networking
status: draft
aliases:
  - OSPF
  - Open Shortest Path First
sources:
  - https://www.rfc-editor.org/rfc/rfc2328
commands:
  - "[[Networking/Cisco IOS/Commands/OSPF (Cisco IOS)|OSPF (Cisco IOS)]]"
---

# Open Shortest Path First (OSPF)
Shortest Path First algorithm (SPF) / Dijkstra's algorithm

## Link State Routing
Each router builds link-state database (LSDB) from flooded LSAs and calculates shortest paths / Routers in the same area converge on the same area-scoped topology information
- Uses more resources (CPU)
- Link state protocols tend to be faster in reacting to changes than distance vector routing
- Originating router refreshes LSA every 30 minutes / LSRefreshTime = 30 min
![[Attachments/Networking/Open Shortest Path First (OSPF)/Exported image 20260724103402-0.png|172.16.1.028 . OSPF is enabled on R4s G10 interfac...]] 
**Received LSA not in LSDB**
1. Add to LSDB
2. Send LSAck
3. Flood LSA to other neighbors
4. Run SPF and calculate new routing table

**LSA in LSDB / LSA Freshness Compare**
1. Sequence Number: Refreshed LSAs get new sequence number, LSA with higher sequence number is more recent
2. Checksum: If sequence numbers are equal, LSA with higher checksum = newer
3. LS Age: How old an LSA is, used if sequence number and checksum are equal
	- MaxAge (60 min): Used to flush an LSA from LSDB 
	- MaxAgeDiff (15 min): Used as freshness tie-breaker between LS Ages
4. After Comparison
	- Received Newer LSA: Update LSDB, flood it
	- Received Older LSA: Keep local copy, send newer copy back
	- LSAs identical: No change

## OSPF Network Types
Neighbors need compatible network types and Hello parameters to form the
intended adjacency
- OSPF uses own protocol (protocol ID 89) / not TCP or UDP
![[Attachments/Networking/Open Shortest Path First (OSPF)/Exported image 20260724103414-6.png|Broadcast Pointtopoint Default on Ethernet, FDDI i...]]

| Router Role                    | Description                                                                                                          |
| ------------------------------ | -------------------------------------------------------------------------------------------------------------------- |
| DR (designated router)         | Routers form full neighbor adjacency with DR                                                                         |
| BDR (backup designated router) | Replaces DR when it goes down                                                                                        |
| DROther                        | A router that is neither DR nor BDR; DROthers normally remain in 2-Way state with one another on a broadcast segment |
**DR/BDR Election**
- Per Multi-access segment
- Highest OSPF interface priority / Default 1 on all router / 0 makes router ineligible
- Highest OSPF Router ID breaks priority tie
- First place: DR, Second place: BDR
- Nonpreemptive: joining router accepts existing DR/BDR


**OSPF Multicast Address**

| Address              | Group         | Use                                                                                                |
| -------------------- | ------------- | -------------------------------------------------------------------------------------------------- |
| 224.0.0.5<br>FF02::5 | AllSPFRouters | multicast to every OSPF router on local link (Hello packets)                                       |
| 224.0.0.6<br>FF02::6 | AllDRouters   | multicast only to DR/BDR, DROthers use it when flooding updates toward them on multi-acess network |

### Broadcast
Ethernet, FDDI interfaces  
Routers dynamically discover neighbors by sending/listening for OSPF hello messages using multicast
- Hello/Dead intervals: 10/40 seconds
![[Attachments/Networking/Open Shortest Path First (OSPF)/Exported image 20260724103415-7.png|DR 192.168.1.030 BDR DR DROther BDR DR 10.0.1.024 ...]]

### Point-to-Point
Used on links with exactly two OSPF routers. It can be configured on Ethernet
as well as used on legacy serial links (PPP, HDLC)
- Automatic Neighbor discovery (multicast hello packets)
- No DR/BDR election
- Hello/Dead intervals: 10/40 seconds

### Non-Broadcast Multi-Access (NBMA)
Used with technologies (Frame Relay and X.25) that doesn't support multicast
- Assumes multi-access topology and establishes adjacencies using unicast hello packets / Elects DR/BDR
- Hello/Dead intervals: 30/120 seconds

### Point-to-Multipoint
Modern solution for NBMA topologies / hub-and-spoke topologies
- Treats network as collection of point-to-point links
- Automatic multicast direct adjacency with neighbors without DR/BDR election
- Hello/Dead intervals: 30/120 seconds

**Point-to-Multipoint Non-Broadcast**
point-to-multipoint without multicast support, requires manual neighbor configuration similar to NBMA type
- Useful for DMVPN Phase 1 or 2

### Loopback
OSPF always advertises loopback interfaces as /32 host route
- Applied automatically to loopback interfaces

## LSA Types (Link-State Advertisements)
### Type 1 (Router LSA)
Describes the router's directly connected links and their state within the area
- Originated by every OSPF router, Flooded within the area
- Identifies the router using its router ID
- OSPFv3: 0x2001 Router LSA

**Link Types**

| Link Type         | Description                                                                                                  | Link ID            |
| ----------------- | ------------------------------------------------------------------------------------------------------------ | ------------------ |
| 1. Point-to-Point | PPP, HDLC, Frame Relay                                                                                       | Neighbor router ID |
| 2 Transit Network | multi-access network (Ethernet)                                                                              | IP address of DR   |
| 3. Stub Network   | Network segment with only one OSPF route (Loopback / Ethernet with no OSPF neighbor)                         | IP network         |
| 4. Virtual Link   | OSPF virtual links: logical Area 0 OSPF connection between two ABRs through common non-backbone transit area | Neighbor router ID |
![[Open Shortest Path First (OSPF)-img-20260827-225336.png]]
**Link Type 4 / Virtual Link**

### Type 2 (Network LSA)
Generated by the DR of each multi-access network (the broadcast network type)
- LSA type 1 tells which routers are connected to a LAN, type 2 tells which routers share that LAN
- Flooded within the area
- OSPFv3: 0x2002 Network LSA

**Fields**
- Link State ID: DR interface IP address on segment
- Advertising Router: Router ID of DR
- Network mask: subnet mask of transit network
- Attached Routers: Router IDs of routers fully adjacent to DR (including the DR)

### Type 3 (Summary LSA)
Allows routers in one area to learn about networks in other areas
- ABR reads local LSDB, generates type 3 LSA for each reachable prefix, floods it into other areas
- OSPFv3: 0x2003 Inter-area Prefix LSA
![[Open Shortest Path First (OSPF)-img-20260827-231723.png]]

### Type 4 (ASBR Summary LSA)
Generated by ABRs to advertises route to ASBR
- LSA for routers to reach an ASBR / Required to find ASBR
- Flooded to all other areas
- OSPFv3: 0x2004 Inter-area Router LSA

### Type 5 (AS-External LSA)
Generated by ASBRs to describe routes to destination outside of the AS (OSPF domain) / redistributes external routes into OSPF
- Flooded to entire OSPF domain
- OSPFv3: 0x4005 AS-External LSA

### Type 7 (NSSA External LSA)
Created by an ASBR located in NSSA / Used inside NSSA
- NSSA ABR translates Type 7 to Type 5 before advertising the external route into rest of OSPF domain
- OSPFv3: Type-7 LSA

### OSPFv3 LSA
OSPFv2 advertises Topology and Network Information inside Type 1 and Type 2
Only Topology adjacencies in OSPFv3 0x2001 and 0x2002, prefix information advertised in 0x0008 and 0x2009 for efficiency

**0x0008 (Link LSA)**
Flooded on the local link
- Router's IPv6 link-local address
- IPv6 prefixes associated with that link
- OSPF capability information

**0x2009 (Intra-Area Prefix LSA)**
Flooded within the area
- IPv6 prefixes that are attached to this router or transit network in the topology
- Stub-network descriptions, network masks, other prefix information

**Flooding Scope**

| Code | Scope                                                        |
| ---- | ------------------------------------------------------------ |
| 0x0  | Link-local scope used for Link LSA                           |
| 0x2  | Area scope, used for LSAs flooded throughout single area     |
| 0x4  | AS scope, used for LSAs flooded within OSPFv3 routing domain |
## OSPF Areas
Set of routers that share the same LSDB
- An area's topology should be contiguous; virtual links are a limited exception used to repair backbone connectivity
- Every non-backbone area needs logical connectivity to Area 0 through an ABR
- OSPF interfaces in the same area must be in the same area
- SPF algorithm takes less time to calculate / LSDB takes less memory
 ![[Attachments/Networking/Open Shortest Path First (OSPF)/Exported image 20260724103412-5.png|Area 0 Backbone 9 7 Area 1 Area 2 Area 3]]
OSPF Domain: Set of routers running an OSPF process / spanning all areas
Backbone (Area 0): Area that all other areas must connect to  
Backbone routers: Routers with at least one interface in Area 0
Internal Routers: All interfaces in the same area
Area Border Routers (ABRs): Routers attached to the backbone and one or more
other areas
- There is no protocol maximum of two areas per ABR
- Separate LSDB for each area
Autonomous System Boundary Router (ASBRs): OSPF router that redistributes routes from outside that OSPF routing domain into OSPF
Intra-area route: Route to a destination inside the same OSPF area  
Interarea route: Route to a destination in a different OSPF area

### Stub Areas
![[Open Shortest Path First (OSPF)-img-20260828-234951.png]]

| Area Type    | LSA Type                                   | Local ASBR  | Default Route              |
| ------------ | ------------------------------------------ | ----------- | -------------------------- |
| Normal       | 3, 4, 5                                    | Allowed     | Not automatic              |
| Stub         | 3, blocks 4, 5                             | Not Allowed | ABR injects Type 3 default |
| Totally Stub | blocks 3, 4, 5                             | Not Allowed | ABR injects Type 3 default |
| NSSA         | 3, permits locally generated 7 blocks 4, 5 | Allowed     | Not generated by default   |
| Totally NSSA | permits locally generated 7 blocks 3, 4, 5 | Allowed     | ABR injects Type 3 default |
- Stub/NSSA routers reach external destinations through default route originated by ABR (Traffic normally directed to ABR to Area 0)
- NSSA (Not So Stubby Area) allows internal ASBR to redistribute routes as Type 7 LSAs
- NSSA ABR translates eligible Type 7 LSAs into Type 5 LSAs for rest of OSPF domain
- Every router in area must agree that it is stub or NSSA
- Area 0 can't be stub or NSSA

## OSPF Path Selection
OSPF path selection process of using LSDB information to choose the best OSPF route for each destination prefix

### Route Path Type

| Type            | Code   |
| --------------- | ------ |
| Intra-Area      | `O`    |
| Inter-Area      | `O IA` |
| NSSA Type 1     | `N1`   |
| External Type 1 | `E1`   |
| NSSA Type 2     | `N2`   |
| External Type 2 | `E2`   |
O > O IA > N1/E1 > N2/E2
- N1 vs E1 / N2 vs E2: same external metric class, OSPF compares cost first 

### Cost Metric
SPF using OSPF cost on LSDB / Used in order to determine the best path
`Interface Cost = Reference Bandwidth / Interface Bandwidth`
- The common default reference bandwidth is 100 Mb/s
- Integer costs below 1 become 1, so the default cannot distinguish many modern high-speed links
- Configure the same appropriate reference bandwidth throughout the OSPF domain
- Equal-cost load balancing

## OSPF Message Type
![[Open Shortest Path First (OSPF)-img-20260827-232450.png]]
![[Attachments/Networking/Open Shortest Path First (OSPF)/Exported image 20260724103408-2.png|Type Name Purpose 1 Hello Neighbor discovery and m...]]

### Hello Packet
Exchange hello packets to form OSPF neighbor adjacency
- Router ID: unique ID of the router
	- Selection Order (OSPF inclusion doesn't matter):
		- manual `router-id`
		- highest up loopback IP
		- highest up non-loopback IP
- Hello/Dead Interval: Must match
- Area ID: Must match
- Router Priority: Used to determine who become DR/BDR
- DR/BDR IP address
- Authentication password: text and MD5 for OSPF authentication
- Stub area flag

## OSPF Neighbors
Main task in configuring and troubleshooting OSPF  
Routers send periodic Hello packets to discover and maintain neighbors.
- `224.0.0.5` is used on multicast-capable OSPFv2 networks
- Defaults are 10 seconds on broadcast and point-to-point networks and 30 seconds on NBMA
- Network masks must match on broadcast and NBMA links, differs for point-to-point and virtual links
- Area capability flags and authentication must be compatible
- IP MTU mismatch leaves neighbors stuck in ExStart/Exchange
	- Router rejects DBDs (carries IP MTU) advertising larger MTU
- Network types:
	- broadcast pairs with NBMA
	- point-to-point with point-to-multipoint
	- Hello/Dead timers must match
	- mixed DR and non-DR types may form an adjacency but describe the link inconsistently

![[Attachments/Networking/Open Shortest Path First (OSPF)/Exported image 20260724103406-1.png|Connection between R1,R2 comes up or OSPF is activ...]]
### Down State
Doesn't know about any OSPF neighbors, R1 sends OSPF hello message
R1 is in Down State
 
### Init State
R2 receives Hello Packet, add an entry for R1 to its OSPF neighbor table  
Hello packet received, own Router ID is not in the hello packet
R2 inserts R1 in Init state
 
### 2-way State
R2 sends Hello packet containing RID of both routers  
R1 inserts R2 in 2-Way state
R1 sends another Hello packet containing both RIDs
Both Routers are in 2-way State
Ready to share LSAs to build a common LSDB
 
### Exstart State
Router with Higher RID: Master, Initiates the exchange, Other Router: Slave  
Initial Database Description (DBD) packets negotiate the master/slave roles and
sequence number
 
### Exchange State
Exchange DBDs which contain list of the LSAs in their LSDB (expressed as LSA headers)
Compares information from DBD and LSDB and decide which LSAs to receive

### Loading State
LSR (Link State Request) messages to request missing LSAs from neighbor router  
LSU (Link State Update) messages send LSAs  
LSAck messages to acknowledge that they received the LSAs
 
### Full State
The neighbors are fully adjacent and have synchronized the LSAs within the relevant flooding scope
On broadcast networks, DROthers normally remain 2-Way with one another while becoming Full with the DR and BDR
- Continues to send and listen hello packets (10 sec by default)
- Dead timer reset (40 sec) when hello packet is received / neighbor removed when 0
- Routers continue to share LSAs as the network changes to synchronize LSDB

## OSPF Filtering
**Local RIB Filtering**
An inbound distribute list prevents matching OSPF routes from entering the
local routing table
- LSDB within area has to be the same, can't filter LSAs within the area

**LSA Type 3 Filtering**
Filter LSA type 3 (inter-area prefixes)
- Configured inbound/outbound only on ABR

**LSA Type 5 Filtering**
Controls which external routes an ASBR is allowed to advertise into OSPF

## OSPFv3
Originally runs on IPv6, uses IPv6 link-local addresses (FE80::/10) for neighbor communication
- Route next hop is neighbor's link-local address
- Router-ID remains unique 32-bit dotted decimal value / Not IPv6
- Address-family extensions allow OSPFv3 to carry IPv4, IPv6 or both unicast route families
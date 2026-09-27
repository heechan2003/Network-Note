---
type: concept
domain: networking
status: draft
---

# Multicast
One source to many destination (group of receivers)
- Only supports UDP traffic
- Unicast (One stream per destination) is not scalable
- Broadcast: Everyone in the domain receives the traffic, Routers don't forward broadcast

Cisco IOS commands: [[Networking/Cisco IOS/Commands/Multicast (Cisco IOS)|Multicast (Cisco IOS)]]

## Multicast IP Address
Multicast IP address represent group of receives
- IPv4 Class D range: First octet 1110 / Range 224.0.0.0 - 239.255.255.255
- IPv6 FF00::/8 range
- Only used as destination address

224.0.0.0 - 224.0.0.255: Reserved by IANA to use for network protocols
- link-local multicast: Not forwarded by routers between subnets

| IPv4        | IPv6     | Usage                             |
| ----------- | -------- | --------------------------------- |
| 224.0.0.1   | FF02::1  | All hosts / IGMP general queries  |
| 224.0.0.2   | FF02::2  | All routers / Also used by HSRPv1 |
| 224.0.0.5   | FF02::5  | OSPF AllSPF Routers               |
| 224.0.0.6   | FF02::6  | DR Routers                        |
| 224.0.0.9   |          | RIPv2 Routers                     |
| 224.0.0.10  | FF02::A  | EIGRP Routers                     |
| 224.0.0.13  | FF02::D  | All PIM Routers                   |
| 224.0.0.22  |          | IGMPv3-capable Routers            |
| 224.0.0.18  | FF02::12 | VRRPv3                            |
| 224.0.0.102 | FF02::66 | HSRPv2                            |

### IP to MAC Mapping
**IPv4**
![[Multicast-img-20260908-153442.png]]
28 bit multicast IP address mapped to 23 bit MAC address
- Drop first 5 bits of IPv4 Address, Map to MAC address one to one
- 224.1.2.3, 239.129.2.3 both mapped to same MAC address 01:00:5e:01:02:03
24-bit MAC address prefix 01-00-5E: Reserved for layer 2 Multicast
- First Octet 0 bit Broadcast/Multicast bit: 1
- 4th Octet First bit fixed to 0 for IPv4 Multicast

**IPv6**
33:33 + final 32 bits of IPv6 multicast address
- FF02::5 = 33:33:00:00:00:05

## Internet Group Management Protocol (IGMP)
Protocol that helps router to figure out interfaces to forward multicast traffic to
![[Multicast-img-20260908-144904.png]]

### IGMP Version 1

| Features           | Function                                                                                                                                                  |
| ------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Membership Report  | Sent by Hosts / multicast-enabled router receives and starts forwarding requested multicast traffic on interface where it received IGMP membership report |
| Membership Query   | Sent by routers to 224.0.0.1 / Hosts that receive respond with membership report, refreshes expiry timer                                                  |
| Report Suppression | Host hears another host's report for the same group and suppresses its own / Only one report per group reaches the router                                 |
### IGMP Version 2

| Features                          | Function                                                                                                                                        |
| --------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| Leave Group Messages              | To stop listening to a multicast group address                                                                                                  |
| Group-Specific Membership Query   | Membership query to a specific group address                                                                                                    |
| MRT (Maximum Response Time) Field | Field in query message / Specifies how much time hosts have to respond to the query                                                             |
| Querier Election Process          | Two routers in same subnet, one of them sends query, Election ensures one active querier / Router with lowest IP address becomes active querier |
### IGMP Version 3
**Source Filtering**
Join multicast groups only from specified source addresses
![[Multicast-img-20260908-163121.png]]

**No Report Suppression**
Drops the Report Suppression feature from IGMPv1, IGMPv2 / every host always sends its own report instead of suppressing it when hearing another host's report for the same group
- Report suppression hid per-host membership state
- worked poorly on bridged/switched LANs
- prevented routers or IGMP-snooping switches from tracking which specific hosts belong to a group

### IGMP Snooping
Constrain Multicast traffic / Listening IGMP traffic between Routers and Hosts
- Host sends membership report / Switch adds entry in CAM table for interface connected to the host
- Host sends leave group / Switch removes entry in CAM table for interface
	- Membership query used for IGMPv1 or hosts that doesn't send leave group
- Without snooping, Layer 2 switch floods multicast frames within VLAN
![[Multicast-img-20260908-164252.png]]

## Protocol Independent Multicast (PIM)
Depends on unicast routing table
- More popular than other multicast routing protocols such as
	- Distance Vector Multicast Routing Protocol (DVMRP)
	- Multicast Open shortest Path First (MOSPF)

**Prune Message**
Tell neighbor router that it doesn't want multicast traffic anymore
- No downstream neighbors that require multicast traffic
- No have hosts on directly connected interfaces require multicast traffic

**Graft Message**
Unprune a pruned interface
- Interface placed in forwarding immediately

### Reverse Path Forwarding (RPF)
Router check source IP address of the multicast packet using unicast routing table
- Next Hop and Outgoing interface that is used to reach the source must match with the interface that source IP address used
- Success: Multicast packet was received on interface used to reach the source
- Discarded: Multicast packet received on another interface (causes loop)
![[Multicast-img-20260908-170250.png]]

### Multicast Forwarding State (mroute entry)
Each entry is keyed as (\*, G) for the shared tree or (S, G) for a source tree

**Incoming interface (IIF)**
RPF interface toward the RP (for \*, G) or toward the source (for S, G)
- packet is accepted only if it arrives on this interface; the RPF check enforces it

**Outgoing Interface List (OIL)**
interfaces with downstream receivers, added by a received IGMP membership report or PIM Join and removed by a Prune or timeout
- The router replicates an accepted packet out every interface in the OIL
- An empty OIL (Null) means no downstream receivers, so the traffic is dropped and the router sends a Prune upstream

### Dense Mode
Flood multicast traffic on all its interfaces except interface where received
- Most subnets in network should receive the multicast traffic
![[Multicast-img-20260908-165742.png]]

### Sparse Mode
Forward multicast traffic only when another router requests it
- Router request multicast traffic when
	- Router receives IGMP membership report from host
	- Router receives request from another router

**Rendezvous Point (RP)**
Central router that acts as a meeting point for sources and receivers
- All multicast traffic forwarded to the RP
- All routers must know IP address of the RP
- 3 ways to learn RP: static configuration, Auto-RP, BSR

**Auto-RP (Cisco Proprietary)**
- Candidate RP: Router that announces itself as RP / Sends RP Announcement on 224.0.1.39
- Mapping Agent: Listens RP Announcement from RP Candidates and makes lists of possible RPs, elects RPs and informs the network with RP Mapping on 224.0.1.40
![[Multicast-img-20260911-220156.png]]

**Bootstrap (BSR) (PIMv2 Standard)**
- Candidate BSR: router that collects information from all available RPs in network, advertises throughout the network (similar to mapping agent)
	- Election: BSR Priority > BSR IP Address
- Candidate RP: Routers advertising themselves to become RP
![[Multicast-img-20260911-220304.png]]

**PIM Designated Router**
Router that will forward PIM Join message from Receiver/Source to RP
- Election: Higher DR priority (default 1) > Higher IP address
- PIM Hello messages are used to elect one DR for each multi-access network
- Receiver: Converts IGMP reports into PIM (\*, G) Joins upstream
- Source: DR encapsulates local source traffic to PIM Register message to RP
- Router-to-Router Joins never go through DR: Picked by RPF neighbor from unicast instead

**Rendezvous Point Tree (RPT)**
Shared tree rooted at the RP, written (\*, G)
- Wildcard \* means any source sending to group G
- Receivers join the RPT toward the RP before any source is known
![[Multicast-img-20260908-175751.png]]
1. Video server forwards multicast packet to R1 / R5 is the RP
2. R1 encapsulates the multicast packets in unicast PIM Register messages to RP
	- RP de-encapsulates and forwards them down the shared tree to receivers
	- RP also sends an (S, G) PIM Join toward the source to build an SPT to it
3. Once native (S, G) traffic reaches the RP, it sends a PIM Register-Stop to R1
	- RP now has the flow natively, so the encapsulated copy is redundant
	- RP also sends Register-Stop immediately if it has no receivers for the group
	- R1 stops encapsulating and starts a register-suppression timer (default 60 seconds); just before it expires R1 sends a Null-Register (header only, no data) to check whether the RP still wants registers
4. Host connected to R6 wants to receive multicast traffic / Sends IGMP membership report for multicast group
5. R6 checks unicast routing table to find RP, sends PIM Join toward R4 on path
6. R4 checks unicast routing table to find RP, sends PIM Join toward RP (R5)

**Shortest Path Tree (SPT)**
Source tree rooted at the source itself, written (S, G)
- S is the unicast address of the source, G is the multicast group
- One entry per source, built by an RPF check toward S
![[Multicast-img-20260908-181035.png]]
1. R6 received multicast traffic through RP, learns source address on traffic
2. Decides to use SPT instead of RPT (R6 > R2 > R1)
3. R6 Sends PIM Join toward R2 > R1
4. R1 and R2 forward multicast traffic through R6
5. R6 sends PIM Prune toward RP

**Source Specific Multicast (SSM)**
PIM-SM restricted to source tress / Only builds SPTs toward sources, No RPs
- Requires IGMPv3
- Receiver can receive the group from a specified source / From IGMPv3
- Reserved Multicast Address Range: 232.0.0.0/8
![[Multicast-img-20260909-214048.png]]

### Bidirectional PIM
Never build SPT (S, G) entry, only allow (\*, G) for shared tree
- Designed for multicast network with many sources and receivers talking to each other
- Traffic can flow up and down the shared tree
- Does not use PIM Register/Stop mechanism: No way for RP to tell source to stop sending traffic
- Designated Forwarder: Only router on segment allowed to send multicast traffic towards RP
	- Election: Lowest unicast routing metric to RP -> Highest IP address
	- Replaces RPF check as loop prevention

### PIM Assert
Two routers upstream of the same multi-access segment forward the same (S, G)
- Duplicate traffic to receivers
- One forwarder per (S, G) per segment

**Tie Breakers**
1. Lowest administrative distance back to source
2. Lowest unicast metric to source
3. Highest IP address on segment

## Multicast Source Discovery Protocol (MSDP)
Connects RPs so sources in one PIM-SM domain can be learned by receivers in another
- RP only knows sources registered within its own domain
- MSDP peers form a TCP session on port 639
![[Multicast-img-20260908-231253.png]]

### Source-Active (SA)
Source Active Messages contain S,G information for RPs in PIM-SM domains
- RP sends SA message describing the source to its MSDP peers
	- Sent every 60 seconds while source keeps sending
- Peer RP sends PM Join toward the source
- Receiving domain builds its own (S, G) tree straight to the source, not through the remote RP

### Anycast RP
Multiple RPs in one domain share the same IP address advertised to IGP
- Sources and receivers reach the nearest RP through unicast routing
- MSDP between the RPs keeps their source lists identical
- Provides RP redundancy and load sharing

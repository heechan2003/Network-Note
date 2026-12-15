---
type: concept
domain: networking
status: draft
sources:
  - https://www.rfc-editor.org/rfc/rfc5059.html
  - https://www.rfc-editor.org/rfc/rfc7761.html
  - https://www.rfc-editor.org/rfc/rfc3618.html
  - https://www.cisco.com/c/en/us/td/docs/routers/ios/config/17-x/ip-multicast/b-ip-multicast/m_imc_msdp_im_pim_sim.html
commands:
  - "[[Networking/Cisco IOS/Commands/Multicast (Cisco IOS)|Multicast (Cisco IOS)]]"
---

# Multicast
One source to many destination (group of receivers)
- Only supports UDP traffic
- Unicast (One stream per destination) is not scalable
- Broadcast: Everyone in the domain receives the traffic

## Multicast IP Address
Multicast IP address represent group of receives
- IPv4 Class D range: First octet 1110 / Range 224.0.0.0 - 239.255.255.255
- IPv6 FF00::/8 range
- Only used as destination address

224.0.0.0 - 224.0.0.255: Reserved by IANA to use for network protocols
- link-local multicast: Not forwarded by routers between subnets

224.0.1.0/24: Internetwork control block, routable control traffic such as Auto-RP

239.0.0.0/8: Administratively scoped (multicast scoping)
- Kept inside an organization by boundary routers; TTL can also limit how far multicast travels

| IPv4        | IPv6     | Usage                             |
| ----------- | -------- | --------------------------------- |
| 224.0.0.1   | FF02::1  | All hosts / IGMP general queries  |
| 224.0.0.2   | FF02::2  | All routers / Also used by HSRPv1 |
| 224.0.0.5   | FF02::5  | OSPF All SPF Routers              |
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

| Features                          | Function                                                                                                                                    |
| --------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- |
| Leave Group Messages              | To stop listening to a multicast group address                                                                                              |
| Group-Specific Membership Query   | Membership query to a specific group address                                                                                                |
| MRT (Maximum Response Time) Field | Field in query message / Specifies how much time hosts have to respond to the query                                                         |
| Querier Election Process          | Routers in same subnet, one of them sends query, Election ensures one active querier / Router with lowest IP address becomes active querier |

**IGMP Timers (Cisco IOS defaults)**
- Query interval: 60 sec / Maximum response time: 10 sec
- Querier timeout: 2 × query interval

### IGMP Version 3
![[Multicast-img-20260908-163121.png]]

**Source Filtering**
Report carries the group plus a source list in one of two modes
- INCLUDE: accept only the listed sources / SSM joins use this mode
- EXCLUDE: accept every source except the listed ones / Empty EXCLUDE list accepts any source same as an IGMPv2 join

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
- Split horizon: the IIF is never in the OIL so a packet is never sent back out the interface it arrived on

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
- 224.0.1.39, 40 are multicast groups but sparse mode can't forward a group before routers know its RP / the Auto-RP groups are flooded in dense mode (sparse-dense mode)
![[Multicast-img-20260911-220156.png]]

**Bootstrap (BSR) (PIMv2 Standard)**
- Candidate BSR: router eligible to become the BSR; only one elected BSR is active, the others stand by
	- Election: Higher BSR Priority > Higher BSR IP Address
	- BSR election is carried by the bootstrap message flood itself
	- Elected BSR collects information from all candidate RPs and floods the RP-set (every candidate RP and the group ranges it serves) unranked
	- Unlike the Auto-RP mapping agent, BSR does not choose an RP per group
- Candidate RP: Routers advertising themselves to become RP / unicast C-RP advertisements to the BSR every 60 s (default)
	- Candidate RP must first learn the BSR address from bootstrap messages
- BSR messages are sent to 224.0.0.13 (all PIM routers) with TTL 1 and re-sent hop by hop so no dense mode is needed unlike Auto-RP
![[Multicast-img-20260911-220304.png]]

Each router selects the RP for a group locally from the RP-set (RFC 7761)
1. Longest match on the group range
2. Highest C-RP priority (lowest priority value)
3. Highest PIM hash value
4. Highest RP IP address

**PIM Designated Router**
Router that represents a segment's receivers and sources toward the RP: Joins for receivers, Registers for sources
- Election: Higher DR priority (default 1) > Higher IP address
- PIM Hello messages are used to elect one DR for each multi-access network
- Hello sent every 30 sec / neighbor hold time is 3.5 × hello = 105 sec
- Preemptive: re-elected as soon as a Hello carries a better priority / No backup DR unlike OSPF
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
	- Trigger is the SPT threshold not path length: Cisco IOS default is 0 so the last-hop router switches on the first packet from a new source
	- threshold `infinity`: last-hop router never switches and source traffic stays on the RPT
3. R6 Sends PIM Join toward R2 > R1
4. R1 and R2 forward multicast traffic through R6
5. R6 sends an (S, G, RPT) Prune toward RP: stop sending this source on the shared tree, keep the rest of the group
	- (\*, G) entry stays while receivers remain so first packets from new sources still arrive over the RPT

**Source Specific Multicast (SSM)**
PIM-SM restricted to source trees / Only builds SPTs toward sources, No RPs
- Requires IGMPv3
- Receiver can receive the group from a specified source / From IGMPv3
- Reserved Multicast Address Range: 232.0.0.0/8: Tells routers a group is SSM 
	- skip the RP lookup, build no (\*, G) state
	- join straight toward the source as (S, G)
- channel is the (S, G) pair: different sources can reuse the same group address without clashing
![[Multicast-img-20260909-214048.png]]

### Bidirectional PIM
Traffic can flow up and down the shared tree
- Designed for multicast network with many sources and receivers talking to each other
- Sources and receivers are treated alike
	- source's traffic is forwarded up toward the RP natively
	- no join and no (S, G) state
	- (\*, G) joins pull it down to receivers
- Does not use PIM Register/Stop mechanism: first packet already travels natively up the tree to the RP, so nothing needs encapsulating or stopping
	- No way for RP to tell source to stop sending traffic

**Designated Forwarder (DF)**
Only router on segment allowed to send multicast traffic towards RP
- Election: Lowest unicast routing metric to RP, Highest IP address
- Elected per link (and per RP): router can be DF on one link and not on another
- Replaces RPF check as loop prevention: Always the router closest to the RP so upstream traffic only moves closer to the RP and never loops back

![[Multicast-img-20261015-160306.png]]

### PIM Assert
![[Multicast-img-20261123-170541.png]]
Two routers upstream of the same multi-access segment forward the same (S, G)
- Duplicate traffic to receivers
- Rare in sparse mode because only the Designated Router joins for receivers
- One forwarder per (S, G) per segment
- Winner keeps forwarding / losers prune their outgoing interface on that segment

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
- Peer RP sends PIM Join toward the source
- Receiving domain builds its own (S, G) tree straight to the source, not through the remote RP

### Peer-RPF Check
RP accepts and floods an SA only if it arrives from the MSDP peer on the best path back toward the originating RP any other copy is silently dropped
- Purpose: prevents SA messages from looping between RPs that are peered in a partial mesh
- Mesh group: fully meshed RPs accept SAs from each other without the check and do not re-flood them to other mesh group members, so a full mesh avoids loops on its own

| Sending peer                                                       | SA accepted when                                                                                              |
| ------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------- |
| iBGP peer                                                          | Peer's address equals the BGP neighbor that advertised the best path to the originating RP (not the next hop) |
| eBGP peer                                                          | First AS in the best path to the originating RP equals the peer's AS                                          |
| Not a BGP peer                                                     | First AS in the best path to the originating RP equals the origin AS of the path to the sending peer          |
| Originating RP, only MSDP peer, default peer, or mesh group member | Always (check skipped)                                                                                        |

### Anycast RP
Multiple RPs in one domain share the same IP address advertised to IGP
- Sources and receivers reach the nearest RP through unicast routing
- MSDP between the RPs keeps their source lists identical
- Provides RP redundancy and load sharing

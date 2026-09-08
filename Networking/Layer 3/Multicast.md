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

## Multicast IP Address
Multicast IP address represent group of receives
- IPv4 Class D range: First octet 1110 / Range 224.0.0.0 - 239.255.255.255
- IPv6 FF00::/8 range
- Only used as destination address

224.0.0.0 - 224.0.0.255: Reserved by IANA to use for network protocols
- link-local multicast: Not forwarded by routers between subnets

| IPv4        | IPv6    | Usage                             |
| ----------- | ------- | --------------------------------- |
| 224.0.0.1   | FF02::1 | All hosts / IGMP general queries  |
| 224.0.0.2   | FF02::2 | All routers / Also used by HSRPv1 |
| 224.0.0.5   | FF02::5 | OSPF AllSPF Routers               |
| 224.0.0.6   | FF02::6 | DR Routers                        |
| 224.0.0.9   |         | RIPv2 Routers                     |
| 224.0.0.10  | FF02::A | EIGRP Routers                     |
| 224.0.0.13  | FF02::D | All PIM Routers                   |
| 224.0.0.22  |         | IGMPv3-capable Routers            |
| 224.0.0.18  |         | VRRP                              |
| 224.0.0.102 |         | HSRPv2                            |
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

| Features          | Function                                                                                                                                                  |
| ----------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Membership Report | Sent by Hosts / multicast-enabled router receives and starts forwarding requested multicast traffic on interface where it received IGMP membership report |
| Membership Query  | Sent by routers to 224.0.0.1 / Hosts that receive respond with membership report, refreshes expiry timer                                                  |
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
- Next Hop and Outgoing interface that is used to reach the source
- Success: Multicast packet was received on interface used to reach the source
- Discarded: Multicast packet received on another interface (causes loop)
![[Multicast-img-20260908-170250.png]]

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

**Bootstrap (BSR) (PIMv2 Standard)**
- Candidate BSR: router that collects information from all available RPs in network, advertises throughout the network (similar to mapping agent)
- Candidate RP: Routers advertising themselves to become RP

**Root Path Tree (RPT)**
![[Multicast-img-20260908-175751.png]]
1. Video server forwards multicast packet to R1
2. R1 encapsulates first multicast packet in PIM Register message to RP
	- RP receives the message if there is at least one receiver
	- RP sends PIM Register Stop message to R1 if there are none
		- R1 starts suppression timer (default 60 seconds)n and then sends another packet called PIM Register Null
3. Host connected to R6 wants to receive multicast traffic / Sends IGMP membership report for multicast group
4. R6 checks unicast routing table to find RP, sends PIM Join toward R4 on path
5. R4 checks unicast routing table to find RP, sends PIM Join toward RP

**Source Path Tree (SPT)**
![[Multicast-img-20260908-181035.png]]
1. R6 received multicast traffic through RP, learns source address on traffic
2. Decides to use SPT instead of RPT (R6 > R2 > R1)
3. R6 Sends PIM Join toward R2 > R1
4. R1 and R2 forward multicast traffic through R6
5. R6 sends PIM Prune toward RP
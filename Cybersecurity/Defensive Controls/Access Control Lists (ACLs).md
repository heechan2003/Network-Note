---
type: concept
domain: cybersecurity
status: reviewed
aliases:
  - Access Control List
  - ACL
commands:
  - "[[Networking/Cisco IOS/Commands/ACL (Cisco IOS)|ACL (Cisco IOS)]]"
---

# Access Control Lists (ACLs)
An access control list (ACL) is an ordered policy used to permit, deny, or classify traffic
- Ordered sequence of ACEs (Access Control Entries)
- Can be applied to an interface, control plane, management line, VLAN, routing feature, or other policy attachment point
- Classic Cisco routed interface supports one IPv4 ACL and one IPv6 ACL in each direction
- Router processes ACEs in order, top to bottom / ACL process stopped when a packet matches ACE

**Implicit Deny**
![[Attachments/Cybersecurity/Access Control Lists (ACLs)/Exported image 20260724141355-0.png|ACL 2 Src 10.0.0.1 1 if source IP 192.168.1.024, D...]]
Packet doesn't match any ACE
- Implicit Deny at the end of all ACLs

**Processing Order**
1. Inbound PACL
2. Inbound VACL
3. Inbound ACL
4. Outbound ACL
5. Outbound VACL

## Standard ACLs
Match traffic based only on the source IP address of the packet
- Placing a standard ACL near the destination is a rule of thumb because it cannot distinguish destinations, not a protocol requirement
- Standard Numbered ACLs: Identified with numbers (ie ACL 1, AC 2, etc / 1 - 99 and 1300 - 1999)
![[Attachments/Cybersecurity/Access Control Lists (ACLs)/Exported image 20260724141357-1.png|R1show accesslists Standard IP access list 1 10 pe...]]

## Extended ACLs
Match traffics based on multiple precise parameters, Layer 4 protocol / port, Source, Destination Address
- Placing an extended ACL near the source can discard unwanted traffic early, but topology, asymmetric routing, operations, and policy can justify another placement
- Extended Numbered ACLs: Identified with Numbers (ie ACL 100, 101 etc / 100 - 199, 2000 - 2699)

## PACL (Port ACL)
ACL applied to a Layer 2 switch port; filters all traffic entering the port, whether bridged within the VLAN or later routed by an SVI
- IP ACL matches IP packets by Layer 3/4 fields; MAC ACL matches only non-IP packets
- Direction: older platforms inbound only; Catalyst 9000 supports inbound and outbound
- Doesn't filter Layer 2 control traffic such as CDP, VTP, DTP, PAgP, UDLD, and STP

## VACL (VLAN Access List)
Cisco VLAN access map (VACL) filters traffic traversing a VLAN, including
bridged traffic that a routed ACL would not see
- No direction: checks traffic entering and leaving the VLAN
- Supported match/action clauses vary by platform

## Infrastructure ACL (iACL)
![[Access Control Lists (ACLs)-img-20260924-190037.png]]
Edge ACL that protects the device's own control plane rather than transit traffic
- Applied inbound at network edge interfaces to permit only expected management/routing traffic to the infrastructure's own addresses
- permits transit traffic to pass through untouched

## Time-based ACL
![[Access Control Lists (ACLs)-img-20260924-190124.png]]
Standard or extended ACE whose match is additionally gated by a configured time range
- Same permit/deny logic as a normal ACE, active only while its associated time range is in effect
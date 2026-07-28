---
type: concept
domain: cybersecurity
status: imported
aliases:
  - Access Control List
  - ACL
---

# Access Control Lists (ACLs)

An access control list (ACL) is an ordered policy used to permit, deny, or
classify traffic. Match fields and actions depend on the platform and ACL type.

- Ordered sequence of ACEs (Access Control Entries)
- Can be applied to an interface, control plane, management line, VLAN, routing
  feature, or other policy attachment point
- A classic Cisco routed interface supports one IPv4 ACL and one IPv6 ACL in
  each direction; other platforms and features differ
- Router processes ACEs in order, top to bottom
- ACL process stopped when a packet matches ACE

## Implicit Deny

![[Attachments/Cybersecurity/Access Control Lists (ACLs)/Exported image 20260724141355-0.png|ACL 2 Src 10.0.0.1 1 if source IP 192.168.1.024, D...]]

Packet doesn't match any ACE.

- Implicit Deny at the end of all ACLs

## Standard ACLs

Match traffic based only on the source IP address of the packet.

- Placing a standard ACL near the destination is a rule of thumb because it
  cannot distinguish destinations, not a protocol requirement

**Standard Numbered ACLs:** Identified with numbers (ie ACL 1, AC 2, etc / 1 - 99 and 1300 - 1999).

![[Attachments/Cybersecurity/Access Control Lists (ACLs)/Exported image 20260724141357-1.png|R1show accesslists Standard IP access list 1 10 pe...]]

**Standard Named ACLs:** Identified with a name (ie BLOCK_BOB).

## Extended ACLs

Match traffics based on multiple precise parameters, Layer 4 protocol / port, Source, Destination Address.

- Placing an extended ACL near the source can discard unwanted traffic early,
  but topology, asymmetric routing, operations, and policy can justify another
  placement

**Extended Numbered ACLs:** Identified with Numbers (ie ACL 100, 101 etc / 100 - 199, 2000 - 2699).

## VACL (VLAN Access List)

A Cisco VLAN access map (VACL) filters traffic traversing a VLAN, including
bridged traffic that a routed ACL would not see. Exact interaction with routed
traffic and supported match/action clauses varies by platform.

## Related Notes

- [[Cybersecurity/Defensive Controls/Firewalls|Firewalls]]
- [[Networking/Cisco IOS/Commands/ACL (Cisco IOS)|ACL commands for Cisco IOS]]

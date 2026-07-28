---
type: concept
domain: cybersecurity
status: imported
aliases:
  - Access Control List
  - ACL
---

# Access Control Lists (ACLs)

Packet filter based on Source/Dest IP address, Source/Dest Layer 4 ports, etc.

- Ordered sequence of ACEs (Access Control Entries)
- Applied to an Interface
- Applied Inbound or Outbound (One ACL each direction)
- Router processes ACEs in order, top to bottom
- ACL process stopped when a packet matches ACE

## Implicit Deny

![[Attachments/Cybersecurity/Access Control Lists (ACLs)/Exported image 20260724141355-0.png|ACL 2 Src 10.0.0.1 1 if source IP 192.168.1.024, D...]]

Packet doesn't match any ACE.

- Implicit Deny at the end of all ACLs

## Standard ACLs

Match traffic based only on the source IP address of the packet.

- Must be configured closest interface to the destination

**Standard Numbered ACLs:** Identified with numbers (ie ACL 1, AC 2, etc / 1 - 99 and 1300 - 1999).

![[Attachments/Cybersecurity/Access Control Lists (ACLs)/Exported image 20260724141357-1.png|R1show accesslists Standard IP access list 1 10 pe...]]

**Standard Named ACLs:** Identified with a name (ie BLOCK_BOB).

## Extended ACLs

Match traffics based on multiple precise parameters, Layer 4 protocol / port, Source, Destination Address.

- Must be configured closest to the source

**Extended Numbered ACLs:** Identified with Numbers (ie ACL 100, 101 etc / 100 - 199, 2000 - 2699).

## VACL (VLAN Access List)

Filters traffic:

- Switched between hosts in same VLAN
- routed out of the VLAN
- Bridged across the switch

## Related Notes

- [[Cybersecurity/Defensive Controls/Firewalls|Firewalls]]
- [[Networking/Cisco IOS/Commands/ACL (Cisco IOS)|ACL commands for Cisco IOS]]

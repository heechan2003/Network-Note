---
type: concept
domain: networking
status: draft
sources:
  - https://www.rfc-editor.org/rfc/rfc792
---

# Internet Control Message Protocol (ICMP)
Network protocol used for diagnostics and network management
- Encapsulated in IP packets
- Delivery is unreliable and best-effort, and many networks rate-limit or filter ICMP, so a missing ICMP message does not by itself prove the underlying path or service is down

## ICMP Header
![[Internet Control Message Protocol (ICMP)-img-20260921-172209.png]]

### Message Types
Type: single byte / Code: single byte

| Type | Name                    | Code | Trigger                                                                          | Used By                |
| ---- | ----------------------- | ---- | -------------------------------------------------------------------------------- | ---------------------- |
| 8    | Echo Request            | -    | Sent to test reachability                                                        | `ping`                 |
| 0    | Echo Reply              | -    | Sent in response to an Echo Request                                              | `ping`                 |
| 3    | Destination Unreachable | 0    | Network Unreachable / No route to the destination network                        | -                      |
| 3    | Destination Unreachable | 1    | Host Unreachable / No route to the destination host                              | -                      |
| 3    | Destination Unreachable | 3    | Port Unreachable / No process listening on the destination UDP port              | UDP-based `traceroute` |
| 3    | Destination Unreachable | 4    | Fragmentation Needed / The packet exceeds the outgoing link MTU and DF is set    | Path MTU Discovery     |
| 11   | Time Exceeded           | 0    | TTL Exceeded in Transit / A router decremented TTL to 0 and discarded the packet | `traceroute`           |
| 5    | Redirect                | -    | A router tells a host of a better next hop on the same subnet                    | -                      |
### Checksum
Two bytes checking ICMP Header is corrupt
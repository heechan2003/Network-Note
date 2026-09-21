---
type: command
domain: networking
status: draft
---

# Debugging (Cisco IOS)
```
# show debugging
# debug <feature> <event>
# undebug all
```
`undebug all`: stops all debugging
`debug`
- `ip ospf adj`: Neighbor adjacency and DR/BDR formation
- `ip ospf events`: Hello, SPF, and LSA processing
- `eigrp packets`: Hello, update, query, and reply packets
- `eigrp fsm`: DUAL finite state machine transitions
- `ip bgp`: Neighbor state changes and updates
- `standby`: HSRP state transitions and elections
- `spanning-tree events`: Port state and topology changes
- `etherchannel`: Bundling and LACP/PAgP negotiation
- `ip nat`: Address/port translation events
- `ip icmp`: Echo request/reply and error mess

## Conditional
Set debug condition
```
# {debug | undebug} condition {interface <name> | ip address <address> | mac-address <address> | ...}
```

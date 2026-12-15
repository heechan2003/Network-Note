---
type: command
domain: networking
status: draft
sources:
  - https://www.cisco.com/c/en/us/support/docs/dial-access/integrated-services-digital-networks-isdn-channel-associated-signaling-cas/10374-debug.html
  - https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/debug/command/a1/db-a1-cr-book/db-c1.html
---

# Debugging (Cisco IOS)
```text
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
- `ip icmp`: Echo request/reply and error messages

## Operational Risk
CPU delivers every debug message
- On a busy device a broad debug can saturate the CPU, stop the CLI responding, and leave a power cycle as the only recovery
- Check headroom before enabling anything / never run `debug all` in production
```text
# show processes cpu
```

### Cost by Debug Class
Cost scales with rate of matching events rather than how many debugs are enabled
- Per-packet, Per-transaction debugs need access list or a condition before use
- Protocol event debugs are generally safe

| Debug Class     | Example                     | Output Rate                                   |
| --------------- | --------------------------- | --------------------------------------------- |
| Per-packet      | `debug ip packet detail`    | One message per packet reaching the processor |
| Per-transaction | `debug ip nat translations` | One message per translation                   |
| Protocol event  | `debug ip ospf adj`         | One message per state change                  |

### Safe Enablement
1. Confirm CPU headroom with `# show processes cpu`.
2. Move output off the console with `(config)# no logging console` and `(config)# logging buffered <buffer-size> debugging`, then read it with `# show logging`
3. Scope the debug with an access list or a condition, then enable the narrowest form that answers the question
4. Stop with `# undebug all` as soon as the needed output is captured.

## Scope Limiting
### Conditional Debugging
```text
# debug condition {interface <interface-type> <interface-number> | ip <ip-address> | mac-address <mac-address> | username <username> | vlan <vlan-id>}
# no debug condition {<condition-id> | all}
# show debug condition
```
Condition filters every debug currently running
- persists until it is removed or the device reboots

### Access List Scoped Packet Debugging
```text
# debug ip packet [<access-list-number>] [detail]
```
Access list limits output to the packets it permits
- Shows only packets to or from the router itself / transit traffic forwarded by [[Networking/Fundamentals/Network Planes#Forwarding Tables|CEF]] or in hardware does not appear

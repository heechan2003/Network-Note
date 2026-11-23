---
type: command
domain: networking
status: draft
sources:
  - https://www.cisco.com/c/en/us/td/docs/routers/ios-xe/ip-multicast/ip-multicast/m_imc_basic_cfg-0.html
  - https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/multicast/multicast-configuration-guide/igmp.html
  - https://www.cisco.com/c/en/us/td/docs/routers/ios/config/17-x/ip-multicast/b-ip-multicast/m_ip6-mcast-pim-sm-0.html
concepts:
  - "[[Networking/Layer 3/Multicast|multicast]]"
---

# Multicast (Cisco IOS)
Cisco IOS commands for multicast routing, PIM, and IGMP.

## Verification
```text
# show ip mroute [<group-address> [<source-address>]]
# show ip pim interface
# show ip pim neighbor
# show ip pim rp [mapping]
# show ip rpf <source-address>
# show ip igmp groups
# show ip igmp interface [<interface-name>]
```

`show ip mroute` displays multicast forwarding state
- `D` Dense: Entry operates in dense mode
- `S` Sparse: Entry operates in sparse mode
- `C` Connected: member of the group is directly connected to the router
- `J` Join SPT: Router that will switch from shared tree to SPT once source traffic shows up
- `T` SPT-bit set: Router that received multicast traffic for source on the incoming interface of (S, G) entry
- `P` Pruned: Entry has no forwarding outgoing interfaces
- `A` on an outgoing interface: Assert winner for that segment (different from entry flag `A`, MSDP advertisement candidate)
Verify the RPF interface and next hop against the unicast route towards the multicast source

## IPv4 Multicast Routing
```text
(config)# ip multicast-routing
(config-if)# ip pim {dense-mode | sparse-mode | sparse-dense-mode}
```

Enable multicast routing globally
Enable the selected PIM mode on every multicast-facing routed interface

## PIM Sparse Mode
```text
(config)# ip pim rp-address <rp-address> [<access-list>] [override]
```

Configure the same reachable RP address on participating PIM-SM routers
- optional ACL limits the groups served by that RP

### Auto-RP
```text
(config)# ip pim send-rp-announce <interface-name> scope <ttl> [group-list <access-list>]
(config)# ip pim send-rp-discovery [<interface-name>] scope <ttl>
```
`send-rp-announce`: candidate RP announces itself on 224.0.1.39
`send-rp-discovery`: mapping agent advertises RP-to-group mappings on 224.0.1.40

```text
(config-if)# ip pim sparse-dense-mode
(config)# ip pim autorp listener
```
Options to flood Auto-RP groups before the RP is known
- `sparse-dense-mode`: groups without a known RP fall back to dense mode
- `autorp listener`: keeps interfaces in sparse mode and floods only the two Auto-RP groups in dense mode

### Source-Specific Multicast
```text
(config)# ip pim ssm {default | range <access-list>}
```

`default` uses the default IPv4 SSM range, `232.0.0.0/8`
SSM receivers join a specific `(S,G)` channel and do not use an RP

### Bidirectional PIM
```text
(config)# ip pim bidir-enable
(config)# ip pim rp-address <rp-address> [<access-list>] bidir
```

### Neighbor Filtering
```text
(config-if)# ip pim neighbor-filter <access-list>
```
ACL-based restriction on which routers may become PIM neighbors on the interface

## IGMP Membership
```text
(config-if)# ip igmp version {2 | 3}
(config-if)# ip igmp join-group <group-address>
(config-if)# ip igmp static-group <group-address>
```

`join-group` makes the router itself a group member, so it receives the stream
`static-group` instead creates a permanent outgoing-interface entry without the router receiving the stream

## IGMP Snooping

```text
# show ip igmp snooping [vlan <vlan-id>]
# show ip igmp snooping groups [vlan <vlan-id>]
# show ip igmp snooping mrouter [vlan <vlan-id>]
# show ip igmp snooping querier [vlan <vlan-id>] [detail]
```

```text
(config)# ip igmp snooping
(config)# ip igmp snooping vlan <vlan-id>
(config)# ip igmp snooping vlan <vlan-id> mrouter interface <interface-name>
(config)# ip igmp snooping querier
(config)# ip igmp snooping querier address <ipv4-address>
```

Snooping is commonly enabled by default on Catalyst switches
Configure a snooping querier only when the VLAN has no multicast router sending IGMP queries

## IPv6 Multicast
```text
# show ipv6 mroute
# show ipv6 pim interface
# show ipv6 pim neighbor
# show ipv6 mld groups
```

```text
(config)# ipv6 multicast-routing
(config-if)# ipv6 pim enable
(config)# ipv6 pim rp-address <ipv6-address> [<group-address-list>]
(config-if)# ipv6 mld join-group <ipv6-multicast-address>
```

IPv6 multicast uses MLD rather than IGMP
Enable IPv6 unicast routing and IPv6 addressing before enabling IPv6 multicast routing

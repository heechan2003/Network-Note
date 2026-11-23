---
type: command
domain: networking
status: reviewed
sources:
  - https://www.cisco.com/c/en/us/td/docs/routers/ios/config/17-x/ip-routing/b-ip-routing/m_irb-bi-fwd-det-0-1.html
  - https://www.cisco.com/c/en/us/td/docs/routers/ios-xe/ip-routing/b-ip-routing/m_irg-sup-for-bfd.html
  - https://www.cisco.com/c/en/us/td/docs/routers/ios/config/17-x/ip-routing/b-ip-routing/m_ire-rte-auth.html
concepts:
  - "[[Networking/Layer 3/Routing Fundamentals|Routing Fundamentals]]"
---

# Routing (Cisco IOS)
Cisco IOS commands for the routing table, static routes, and settings shared by routing protocols.

## Routing Table and Protocols
```text
# show ip route
```

- `L`: local host route for an address assigned to the router
- `C`: directly connected network
- `S`: static route
- `O`: core OSPF route
	- `IA`: routes learned through an ABR (internal OSPF)
	- `E1/2`: external type 1 (metric includes internal cost) / 2 (metric normally dominates)
	- `N1/2`: NSSA external type 1/2
- `D`: EIGRP internal
	- `EX`: external
- `B`: BGP
- `R`: RIP

Values in brackets are shown as `[administrative-distance/metric]`.

```text
# show ip protocols
```

This reports configured IPv4 routing protocols and many of their parameters.
Router-ID selection is protocol- and platform-specific. For OSPF, explicitly
configure a stable router ID rather than relying on automatic selection.

## Static Routes
```text
(config)# ip route <destination-address> <subnet-mask> <next-hop-address> [<administrative-distance>]
(config)# ip route <destination-address> <subnet-mask> <exit-interface> [<administrative-distance>]
(config)# ip route <destination-address> <subnet-mask> <exit-interface> <next-hop-address> [<administrative-distance>]
```

The final value is administrative distance, not a route metric. A next-hop-only
route is recursively resolved. An exit-interface-only route is most suitable
for point-to-point links; on a multi-access Ethernet network it can cause the
router to resolve each destination as if it were directly connected. A fully
specified route supplies both interface and next hop.

## Route Removal
```text
# clear ip route *
# clear ip route <address>
```

These operational commands clear matching IPv4 routes. Routing protocols may
reinstall learned routes; behavior varies by route source and platform.

## Protocol Settings
### Automatic Summarization
```text
(config-router)# [no] auto-summary
```
legacy behavior that summarizes at classful boundaries
- RIPv2/EIGRP: subnets advertised out an interface in a different classful network are automatically replaced by the classful summary
	- `no auto-summary` needed for discontiguous networks
- BGP: `network` command without `mask` advertises the classful network if any subnet of it is in the routing table
	- redistributed routes are also summarized to classful

### Multipath
```text
(config-router)# maximum-paths <path-count>
```

This sets the maximum number of eligible parallel routes; equal- or
unequal-cost behavior depends on the routing protocol and its other settings.

### Administrative Distance
```
(config-router)# distance eigrp <internal-ad> <external-ad>
(config-router)# distance ospf external <ad> inter-area <ad> intra-area <ad>
```

## Authentication Key Chains
```text
(config)# key chain <key-chain-name>
(config-keychain)# key <key-id>
(config-keychain-key)# key-string <key-string>
```

## Bidirectional Forwarding Detection (BFD)
```text
# show bfd neighbors [details]
```

### Session Parameters
```text
(config-if)# bfd interval <transmit-interval-ms> min_rx <receive-interval-ms> multiplier <multiplier>
```

`interval`: sets the desired minimum transmit interval
`min_rx`: sets the required minimum receive interval
`multiplier`: controls how many missed packets cause session to be down

### IGP Registration
```text
(config-router)# bfd all-interfaces
(config-if)# ip ospf bfd
```

### BGP Registration
```text
(config-router)# neighbor <neighbor-address> fall-over bfd
```

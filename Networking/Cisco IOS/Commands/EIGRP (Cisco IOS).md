---
type: command
domain: networking
status: verified
sources:
  - https://www.cisco.com/c/en/us/td/docs/routers/ios-xe/ip-routing/b-ip-routing/m_ire-enhanced-igrp.html
  - https://www.cisco.com/c/en/us/td/docs/routers/ios-xe/ip-routing/b-ip-routing/m_ire-eigrp-stub-rtg.html
  - https://www.cisco.com/c/en/us/td/docs/routers/ios/config/17-x/ip-routing/b-ip-routing/m_ire-rte-auth.html
  - https://www.cisco.com/c/en/us/td/docs/routers/ios-xe/ip-routing/b-ip-routing/m_eigrp-route-map.html
  - https://www.cisco.com/c/en/us/td/docs/routers/ios/config/17-x/ip-routing/b-ip-routing/m_ip6-route-eigrp-xe.html
  - https://www.cisco.com/c/en/us/support/docs/ip/enhanced-interior-gateway-routing-protocol-eigrp/200156-Configure-EIGRP-Named-Mode.html
last_verified: 2026-08-25
concepts:
  - "[[Networking/Layer 3/Enhanced Interior Gateway Routing Protocol (EIGRP)|EIGRP]]"
---

# EIGRP (Cisco IOS)

## Verification
```text
# show ip eigrp neighbors [detail]
# show ip eigrp interfaces [detail]
# show ip eigrp topology [all-links | active | zero-successors]
# show ip route eigrp
```

- `all-links` includes paths that do not satisfy the feasibility condition
- `active` shows routes for which EIGRP is currently querying
- `zero-successors` helps identify routes without a usable successor

**Neighbor Table**
- `Hold`: hold-down timer per neighbor, adjacency dropped once expired (15 sec default)
- `Q cnt`: Number of EIGRP packets (Update, Query, Reply) in the queue awaiting transmission (Ideally 0 / Indication of congestion if not)

**Topology Entry**

| Code | Meaning                                                                                                          |
| ---- | ---------------------------------------------------------------------------------------------------------------- |
| `P`  | Passive - Route is stable                                                                                        |
| `A`  | Active - EIGRP is actively trying to find a new path                                                             |
| `U`  | An outgoing Update is pending for the route                                                                      |
| `Q`  | An outgoing Query is pending for the route                                                                       |
| `R`  | An outgoing Reply is pending for the route                                                                       |
| `r`  | Query was sent and EIGRP is waiting for a Reply from that path                                                   |
| `s`  | Stuck in Active (SIA) status - EIGRP has not received reply to a query packet from neighbors within allowed time |
## Configuration
```text
(config)# router eigrp <autonomous-system>
(config-router)# eigrp router-id <router-id>
(config-router)# network <ipv4-address> [<wildcard-mask>]
(config-router)# passive-interface default
(config-router)# no passive-interface <interface-name>
```

```text
(config)# router eigrp <instance-name>
(config-router)# address-family ipv4 unicast autonomous-system <autonomous-system>
(config-router-af)# eigrp router-id <router-id>
(config-router-af)# network <ipv4-address> [<wildcard-mask>]
(config-router-af)# af-interface default
(config-router-af-interface)# passive-interface
(config-router-af-interface)# exit-af-interface
(config-router-af)# af-interface <interface-name>
(config-router-af-interface)# no passive-interface
```

neighboring routers must use a compatible autonomous-system number and address family
- `instance name`: locally significant, uses Wide metric (64-bit calculation)

## IPv6
```text
(config)# ipv6 router eigrp <autonomous-system>
(config-rtr)# eigrp router-id <router-id>
(config-rtr)# no shutdown
(config-if)# ipv6 eigrp <autonomous-system>
(config)# router eigrp <instance-name>
(config-router)# address-family ipv6 unicast autonomous-system <autonomous-system>
(config-router-af)# eigrp router-id <router-id>
(config-router-af)# af-interface <interface-name>
(config-router-af-interface)# shutdown
```
- classic mode has no `network` command: each interface joins with `ipv6 eigrp`
- classic process has a shutdown feature and runs only after `no shutdown`
- router ID is still a 32-bit dotted-decimal value / set it manually when the router has no IPv4 address
- Named mode enables EIGRP on every IPv6 interface automatically

## Metric Inputs
```text
(config-router)# metric weights 0 <k1> <k2> <k3> <k4> <k5>
(config-route-af)# metric weights 0 <k1> <k2> <k3> <k4> <k5> <k6>
(config-if)# bandwidth <kilobits-per-second>
(config-if)# delay <tens-of-microseconds>
```

These values influence routing metrics; they do not directly change interface
speed or introduce forwarding delay.

## Path Selection
```text
(config-router)# maximum-paths <path-count>
(config-router)# variance <multiplier>
```

```text
(config-router-af)# topology base
(config-router-af-topology)# maximum-paths <path-count>
(config-router-af-topology)# variance <multiplier>
```


## Stub Routing
```text
(config-router)# eigrp stub [leak-map <route-map-name>] [connected] [static] [summary] [redistributed]
(config-router)# eigrp stub receive-only
```

```text
(config-router-af)# eigrp stub [leak-map <route-map-name>] [connected] [static] [summary] [redistributed]
(config-router-af)# eigrp stub receive-only
```

With no options, an EIGRP stub advertises connected and summary routes
`receive-only` cannot be combined with the other stub options.

## Summarization
```text
(config-if)# ip summary-address eigrp <autonomous-system> <summary-address> <subnet-mask> [<administrative-distance>] [leak-map <route-map-name>]
```

```text
(config-router-af)# af-interface <interface-name>
(config-router-af-interface)# summary-address <summary-address> <subnet-mask> [<administrative-distance>] [leak-map <route-map-name>]
```

Summary is advertised out of the configured interface
- Leak map permits selected component routes to be advertised with the summary

## Route Filtering
```text
(config-router)# distribute-list <acl-name-or-number> {in | out} [<interface-name>]
(config-router)# distribute-list prefix <prefix-list-name> {in | out} [<interface-name>]
(config-router)# distribute-list route-map <route-map-name> {in | out}
```

```text
(config-router-af)# topology base
(config-router-af-topology)# distribute-list <acl-name-or-number> {in | out}
(config-router-af-topology)# distribute-list prefix <prefix-list-name> {in | out}
(config-router-af-topology)# distribute-list route-map <route-map-name> {in | out}
```

## Timers
```text
(config-if)# ip hello-interval eigrp <autonomous-system> <seconds>
(config-if)# ip hold-time eigrp <autonomous-system> <seconds>
```

```text
(config-router-af)# af-interface <interface-name>
(config-router-af-interface)# hello-interval <seconds>
(config-router-af-interface)# hold-time <seconds>
```

## Authentication
Router authenticates source of each routing update packet
```text
(config-if)# ip authentication mode eigrp <autonomous-system> md5
(config-if)# ip authentication key-chain eigrp <autonomous-system> <key-chain-name>
```

```text
(config-router-af)# af-interface <interface-name>
(config-router-af-interface)# authentication mode md5
(config-router-af-interface)# authentication key-chain <key-chain-name>
(config-router-af-interface)# authentication mode hmac-sha-256 {0 | 7} <password>
```

All neighbors on a link must use compatible authentication settings and keys
- MD5 uses the configured key chain
- HMAC-SHA-256 uses the password supplied in command
- optional accept/expire lifetime configuration for keys

---
type: command
domain: networking
status: verified
sources:
  - https://www.cisco.com/c/en/us/td/docs/routers/ios/config/17-x/ip-routing/b-ip-routing/m_irg-basic-net-0.html
  - https://www.cisco.com/c/en/us/td/docs/routers/ios/config/17-x/ip-routing/b-ip-routing/m_irg-external-sp-0.html
  - https://www.cisco.com/c/en/us/td/docs/routers/ios-xe/ip-routing/b-ip-routing/m_irg-int-features-0.html
  - https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/iproute_bgp/command/irg-cr-book/bgp-c1.html
  - https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/iproute_bgp/command/irg-cr-book/bgp-m1.html
  - https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/iproute_bgp/command/irg-cr-book/bgp-s1.html
  - https://www.cisco.com/c/en/us/support/docs/ip/border-gateway-protocol-bgp/13753-25.html
last_verified: 2026-09-01
concepts:
  - "[[Networking/Layer 3/Border Gateway Protocol (BGP)|BGP]]"
---

# BGP (Cisco IOS)

## Verification
```text
# show ip bgp [<ipv4-prefix> [<subnet-mask>]]
# show ip bgp summary
# show ip bgp neighbors [<neighbor-address>]
# show ip bgp neighbors <neighbor-address> {advertised-routes | received-routes | routes}
# show ip bgp rib-failure
# show ip route bgp
# show bgp ipv6 unicast [<ipv6-prefix>/<prefix-length>]
# show bgp ipv6 unicast summary
```

### show bgp (BGP Table)
`BGP table version`: counter in the header that increments whenever a best path changes
`*`: Valid BGP path
`>`: Selected Best Path
`i` beside status: Learned through iBGP
`r`: RIB failure; best in BGP but not in routing table
`m`: eligible multi-path
`s`: Suppressed; component route hidden
`next hop` is `0.0.0.0`, `AS_PATH Local`: Network originated on this router

**`Path` Origin Codes**
- `i`: originated with a BGP network statement
- `e`: legacy EGP origin
- `?`: incomplete, commonly redistribution

## Routing Process
```text
(config)# router bgp <local-autonomous-system>
(config-router)# bgp router-id <router-id>
(config-router)# bgp log-neighbor-changes
(config-router)# timers bgp <keepalive-seconds> <hold-seconds>
```

## Neighbor Sessions
```text
(config-router)# neighbor <neighbor-address> remote-as <remote-autonomous-system>
(config-router)# neighbor <neighbor-address> description <description>
(config-router)# neighbor <neighbor-address> update-source <interface-name>
(config-router)# neighbor <neighbor-address> shutdown
(config-router)# neighbor <neighbor-address> transport connection-mode {active | passive}
```

- `neighbor-address`
	- eBGP: directly connected physical interface IP
	- iBGP: neighbor router's loopback ip address
- `remote-as`: creates the neighbor entry
	- Different remote AS makes it eBGP
	- Matching remote AS makes the session iBGP
- `update-source` must agree with the address the remote neighbor is configured
- `transport connection-mode`: default does both
	- `active` only initiates the TCP session
	- `passive` only listens on port 179

## Route Origination
`network` statement requires an exact matching route in the local routing table
- No exact route (for example only the /24s of an intended /16): create one with `(config)# ip route <ipv4-prefix> <subnet-mask> Null0` / Null0 drops traffic for unused parts and never goes down
- address-family activation makes the intended address-family membership clear
- session configuration is shared, activation and routing policy are applied within each address family

### IPv4 Unicast
```text
(config-router)# address-family ipv4 unicast
(config-router-af)# neighbor <neighbor-address> activate
(config-router-af)# network <ipv4-prefix> [mask <subnet-mask>] [route-map <route-map-name>]
(config-router-af)# exit-address-family
```

### IPv6 Unicast
```text
(config-router)# address-family ipv6 unicast
(config-router-af)# neighbor <neighbor-address> activate
(config-router-af)# network <ipv6-prefix>/<prefix-length> [route-map <route-map-name>]
(config-router-af)# exit-address-family
```

### Redistribution
```text
(config-router-af)# redistribute <source-protocol> [<process-id-or-as-number>] [route-map <route-map-name>]
```

### Aggregation and Default Route
```text
(config-router-af)# aggregate-address <ipv4-prefix> <subnet-mask> [summary-only] [as-set]
(config-router-af)# neighbor <neighbor-address> default-originate [route-map <route-map-name>]
```
- Aggregate requires at least one more-specific route in the BGP table.
	- `summary-only` suppresses its component advertisements
	- `as-set` retainstheir AS information
- `default-originate` advertises a default route to one neighbor and can use a route map to make the advertisement conditional

## eBGP
eBGP peers are directly connected by default

```text
(config-router)# neighbor <neighbor-address> ebgp-multihop [<maximum-hop-count>]
(config-router)# neighbor <neighbor-address> update-source <interface-name>
(config-router)# neighbor <neighbor-address> disable-connected-check
```

- `ebgp-multihop`: raises the TTL from 1 (255 when the hop count is omitted)
	- skips the connected check: `disable-connected-check` is not needed
- `disable-connected-check`: permits a single-hop eBGP peer whose neighbor address (e.g. loopback) is not on directly connected subnet
- `update-source`: tells routers to use IP address on their interface as source IP address for eBGP neighbor adjacency

## iBGP
```text
(config-router)# neighbor <neighbor-address> update-source <interface-name>
(config-router)# address-family ipv4 unicast
(config-router-af)# neighbor <neighbor-address> next-hop-self
```
- `next-hop-self` commonly applied toward internal peers when they cannot reach the original external next hop

## Route Policy
### Verification
```text
# show ip bgp regexp <as-regular-expression>
# show ip as-path-access-list [<access-list-number>]
# show ip bgp neighbors <neighbor-address> received-routes
# show ip bgp neighbors <neighbor-address> advertised-routes
# show ip bgp neighbors <neighbor-address> routes
# show ip prefix-list [<prefix-list-name>]
# show route-map [<route-map-name>]
```

`received-routes`: Unmodified, pre-policy routes
`advertised-routes`: shows routes after outbound policy
`routes`: shows routes accepted from the neighbor after inbound policy

### Communities
```text
(config)# ip bgp-community new-format
(config)# ip community-list standard <community-list-name> {permit | deny} <community>
(config-route-map)# match community <community-list-name> [exact-match]
(config-route-map)# set community <community> [additive]
(config-route-map)# set community none
(config-router-af)# neighbor <neighbor-address> send-community [standard | extended | both]
# show ip bgp community <community>
# show ip community-list [<community-list-name>]
```

- `new-format` displays standard communities as `ASN:value`
- `set community` tags matched routes; `additive` preserves communities already attached to the route instead of replacing them
- A community list matches tags for use by a route map
- `send-community` enables community propagation to that neighbor

### Neighbor Policy
```text
(config-router-af)# neighbor <neighbor-address> prefix-list <prefix-list-name> {in | out}
(config-router-af)# neighbor <neighbor-address> distribute-list <acl-name-or-number> {in | out}
(config-router-af)# neighbor <neighbor-address> filter-list <as-path-access-list> {in | out}
(config-router-af)# neighbor <neighbor-address> route-map <route-map-name> {in | out}
(config-router-af)# neighbor <neighbor-address> maximum-prefix <prefix-limit> [<warning-threshold-percent>] [restart <minutes> | warning-only]
```

- Without `warning-only`, exceeding the maximum-prefix limit can terminate the session; exact behavior is platform and release dependent

### Distribute-List Extended ACL
```text
(config)# access-list <acl-number> permit ip <network> <network-wildcard> <subnet-mask> <mask-wildcard>
(config-router-af)# neighbor <neighbor-address> distribute-list <acl-number> in
```

Legacy syntax: extended ACL fields match the route rather than packet addresses
- Source field matches the route's network address
- Destination field matches subnet mask
- Wildcard `0.0.0.0` (or `host`) on both fields matches one exact prefix and length / non-zero wildcards match ranges of networks and prefix lengths

### AS_PATH Filtering

```text
(config)# ip as-path access-list <access-list-number> {permit | deny} <as-regular-expression>
(config-router-af)# neighbor <neighbor-address> filter-list <access-list-number> {in | out}
```

Entries are processed in order and end with an implicit deny
- leftmost AS is nearest and the rightmost AS originated the route
- Use `_` around an AS number to avoid matching it inside a longer ASN
- Test an expression with `show ip bgp regexp` before applying it to a neighbor
- if `asdot` enabled, escape its literal dot, such as `1\.10`

| Expression element | Meaning                                                        |
| ------------------ | -------------------------------------------------------------- |
| `^`                | Beginning of the AS_PATH                                       |
| `$`                | End of the AS_PATH                                             |
| `_`                | AS-number boundary, including the beginning, end, or separator |
| `.`                | Any single character                                           |
| `*`                | Zero or more occurrences of the preceding element              |
| `\`                | Treat the following special character literally                |

| Pattern | Matches |
| ------- | ------- |
| `^$` | Empty AS_PATH; routes originated inside the local AS |
| `.*` | Any AS_PATH, including an empty path |
| `_65001_` | AS 65001 anywhere in the path |
| `^65001_` | A path whose nearest AS is 65001 |
| `_65001$` | A path originated by AS 65001 |
| `^65001$` | A path containing only AS 65001 |

### Non-Transit Policy
```text
(config)# ip as-path access-list <access-list-number> permit ^$
(config-router-af)# neighbor <neighbor-address> filter-list <access-list-number> out
```

## Path Selection
```text
(config-router-af)# neighbor <neighbor-address> weight <weight>
(config-router)# bgp default local-preference <local-preference>
(config-router-af)# maximum-paths <path-count>
(config-router-af)# maximum-paths ibgp <path-count>
```
- `maximum-paths` does not replace best-path selection; it permits eligible equal paths to be installed for multipath forwarding. Supported path counts are platform and software dependent

### MED Comparison
```text
(config-router)# bgp always-compare-med
(config-router)# bgp bestpath med missing-as-worst
```
- `always-compare-med`: compares MED between paths from different neighboring ASes
- `missing-as-worst`: treats a path without a MED as infinity (4,294,967,295) instead of the default 0

### Route-Map Attribute Changes
Route maps can set weight, local preference, MED, AS-path prepending, and communities for more selective policy
```text
(config-route-map)# set weight <weight>
(config-route-map)# set local-preference <local-preference>
(config-route-map)# set as-path prepend <autonomous-system> <prepended-as-path>
(config-route-map)# set origin {igp | egp <autonomous-system> | incomplete}
(config-route-map)# set metric <med>
```

## Policy Refresh
```text
# clear ip bgp {<neighbor-address> | *} [soft {in | out}]
```
- `clear ip bgp ... in`: dynamic inbound soft reset (route refresh)
- `clear ip bgp` without in/out: hard reset
- `soft in`: soft reset

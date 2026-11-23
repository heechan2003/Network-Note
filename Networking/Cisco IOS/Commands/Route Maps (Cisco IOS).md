---
type: command
domain: networking
status: verified
sources:
  - https://www.cisco.com/c/en/us/td/docs/routers/ios-xe/ip-routing/b-ip-routing/m_iri-ip-prot-indep-0.html
  - https://www.cisco.com/c/en/us/td/docs/routers/ios-xe/ip-routing/b-ip-routing/m_iri-pbr.html
  - https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/iproute_pi/command/iri-cr-book/iri-cr-s1.html
last_verified: 2026-08-25
concepts:
  - "[[Networking/Layer 3/Policy Based Routing (PBR)|PBR]]"
  - "[[Networking/Layer 3/Routing Fundamentals#Route Redistribution|Route Redistribution]]"
---

# Route Maps (Cisco IOS)
If-then logic of route map: if (match condition) then (set value)
![[Route Maps (Cisco IOS)-img-20260825-015809.png]]

## Verification
```text
# show route-map [<route-map-name>]
```

## Configuration
```text
(config)# route-map <route-map-name> [permit | deny] [<sequence-number>]
(config)# no route-map <route-map-name> [permit | deny] [<sequence-number>]
```

Route-map sequences are evaluated in ascending sequence order. A sequence with
no `match` clause matches everything. The effect of `permit` or `deny` depends
on the feature that applies the route map.

## Matching
```text
(config-route-map)# match ip address {<acl-name-or-number> | prefix-list <prefix-list-name>}
(config-route-map)# match ipv6 address {<acl-name> | prefix-list <prefix-list-name>}
(config-route-map)# match tag <tag-value> [<tag-value>] ...
(config-route-map)# match route-type {local | internal | external [type-1 | type-2] | level-1 | level-2}
```

- An [[Networking/Cisco IOS/Commands/ACL (Cisco IOS)|ACL]] matches packets or routes that the ACL permits
- An [[Networking/Cisco IOS/Commands/IP Prefix Lists (Cisco IOS)|IP prefix list]] matches routes by destination prefix
- `match tag` selects routes carrying an administrative tag
- `match route-type` selects routes by protocol-specific types such as internal or external

## Redistribution
```text
(config-route-map)# set tag <tag-value>
(config-route-map)# set metric <metric>
```

- Route tags mark routes for later filtering and loop prevention during redistribution; a tag does not change path selection by itself
- `set metric` assigns the metric used by the destination protocol; meaning and exact syntax depend on that protocol

### Tag-Based Loop Prevention
Each direction first denies routes tagged by the opposite direction, then permits and tags everything else. Apply the same configuration on every border router. Here tag 90 marks routes from EIGRP and tag 110 marks routes from OSPF.
```text
(config)# route-map EIGRP-TO-OSPF deny 10
(config-route-map)# match tag 110
(config)# route-map EIGRP-TO-OSPF permit 20
(config-route-map)# set tag 90
(config)# route-map OSPF-TO-EIGRP deny 10
(config-route-map)# match tag 90
(config)# route-map OSPF-TO-EIGRP permit 20
(config-route-map)# set tag 110
(config)# router ospf 1
(config-router)# redistribute eigrp 100 subnets route-map EIGRP-TO-OSPF
(config)# router eigrp 100
(config-router)# redistribute ospf 1 metric 10000 100 255 1 1500 route-map OSPF-TO-EIGRP
```

- A route that originated in OSPF enters EIGRP with tag 110; when the other border router sees it through EIGRP, `EIGRP-TO-OSPF` sequence 10 denies it
- The final `permit` sequence matters: without it, the implicit deny at the end of the route map blocks every untagged route

## Policy-Based Routing
Route maps implement [[Networking/Layer 3/Policy Based Routing (PBR)|Policy-Based Routing]] when applied to transit or locally generated traffic

### Verification
```text
# show ip policy
# show ip local policy
```

### Next-Hop Selection
If all listed next hops are down, PBR falls through to normal destination-based routing
```text
(config-route-map)# set ip next-hop <next-hop-address> [<next-hop-address>] ...
(config-route-map)# set ip default next-hop <next-hop-address> [<next-hop-address>] ...
(config-route-map)# set ip next-hop verify-availability <next-hop-address> <sequence-number> track <object-number>
```
- `default next-hop` uses normal routing table entry first, policy next hop only when no explicit route exists
- `verify-availability` skips a next hop whose tracked object reports down
	- avoid forwarding toward an unusable path
	- Multiple entries are tried in ascending `sequence-number` order

### Transit Traffic
```text
(config-if)# ip policy route-map <route-map-name>
```

### Locally Generated Traffic
```text
(config)# ip local policy route-map <route-map-name>
```

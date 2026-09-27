---
type: command
domain: networking
status: verified
sources:
  - https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/iproute_bgp/command/irg-cr-book/bgp-c1.html
  - https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/iproute_pi/command/iri-cr-book/iri-cr-a1.html
  - https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/ipv6/command/ipv6-cr-book/ipv6-i4.html
last_verified: 2026-08-25
---

# IP Prefix Lists (Cisco IOS)
Rule-based list used to permit/deny IP prefixes based on network address and prefix length
- Used for [[Networking/Layer 3/Border Gateway Protocol (BGP)#Prefix Filtering|BGP prefix filtering]] and in [[Networking/Cisco IOS/Commands/Route Maps (Cisco IOS)#Matching|route-map match clauses]]

## Verification
```text
# show ip prefix-list [<list-name>]
# show ipv6 prefix-list [<list-name>]
```

## IPv4
```text
(config)# ip prefix-list <list-name> [seq <sequence-number>] {permit | deny} <ipv4-prefix>/<prefix-length> [ge <minimum-prefix-length>] [le <maximum-prefix-length>]
(config)# no ip prefix-list <list-name>
```

## IPv6
```text
(config)# ipv6 prefix-list <list-name> [seq <sequence-number>] {permit | deny} <ipv6-prefix>/<prefix-length> [ge <minimum-prefix-length>] [le <maximum-prefix-length>]
(config)# no ipv6 prefix-list <list-name>
```

## Matching
- `ge`: minimum matching prefix length
- `le`: maximum matching prefix length
- `no ge|le`: entry matches specified prefix and prefix length
- Every prefix list ends with an implicit deny

## Application
### RIP and EIGRP
```text
(config-router)# distribute-list prefix <list-name> {in | out} [<interface-name>]
```

### OSPF
```text
(config-router)# distribute-list prefix <list-name> in [<interface-name>]
(config-router)# area <area-id> filter-list prefix <list-name> {in | out}
```

`distribute list`: filters installation into the local routing table (RIB)
- Can be applied on any router
- it does not remove LSAs from the LSDB or stop LSA flooding

`area`: Filters Type-3 summary LSAs as ABR generates them / Acts on LSDB
- `out`: block matching prefixes from leaving the area
- `in`: block matching prefixes from entering the area

### BGP
```text
(config-router-af)# neighbor <neighbor-address> prefix-list <list-name> {in | out}
```

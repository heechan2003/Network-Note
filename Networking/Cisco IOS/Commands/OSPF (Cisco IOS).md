---
type: command
domain: networking
status: draft
sources:
  - https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/iproute_pi/command/iri-cr-book/iri-cr-a1.html
  - https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/iproute_ospf/command/iro-cr-book/ospf-a1.html
  - https://www.cisco.com/c/en/us/support/docs/ip/open-shortest-path-first-ospf/13703-8.html
  - https://www.cisco.com/c/en/us/support/docs/ip/open-shortest-path-first-ospf/6208-nssa.html
  - https://www.cisco.com/c/en/us/td/docs/routers/ios-xe/ip-routing/b-ip-routing/m_ip6-route-ospfv3-add-fam-xe.html
  - https://www.cisco.com/c/en/us/td/docs/routers/ios/config/17-x/ip-routing/b-ip-routing/m_iro-cfg-0.html
  - https://www.cisco.com/c/en/us/td/docs/routers/ios-xe/ip-routing/b-ip-routing/m_ip6-route-ospfv3-auth-ipsec.html
---

# OSPF (Cisco IOS)
Cisco IOS commands for [[Networking/Layer 3/Open Shortest Path First (OSPF)|OSPF]].

## OSPF Verification
```text
# show ip ospf
# show ip ospf neighbor
# show ip ospf interface [<interface-name>]
# show ip ospf border-routers
# show ip ospf database [{summary | asbr-summary | external | nssa-external}] 
# show ip route ospf
```

```text
(config)# router ospf <process-id>
# clear ip ospf process
```
Process selection and clear

## Debugging: Mismatched Hello Parameters
```text
Mismatched hello parameters from <neighbor-address>
Dead R <received-seconds> C <configured-seconds>, Hello R <received-seconds> C <configured-seconds>
```
`R`: value received from the neighbor
`C`: value configured locally
- No adjacency forms while a mismatch persists
- Mismatched OSPF network type is common cause

## Protocol Settings
```text
(config-router)# router-id <router-id>
(config-router)# network <address> <wildcard-mask> area <area-id>
(config-router)# auto-cost reference-bandwidth <megabits-per-second>
```

```text
(config-router)# passive-interface <interface-id>
(config-router)# passive-interface default
(config-router)# no passive-interface <interface-id>
```
For OSPF and EIGRP, a passive interface does not form neighbors or send routing protocol packets / RIP behavior differs
- connected prefix is advertised through other OSPF adjacency

```text
(config-router)# neighbor <neighbor-address>
```
Static neighbor configuration is used with OSPF network types that do not support dynamic neighbor discovery such as non-broadcast NBMA

## Areas and Border Routers
An area ID can be written as a decimal number or in dotted-decimal format

### Stub Areas
```text
(config-router)# area <area-id> stub
(config-router)# area <area-id> stub no-summary
(config-router)# area <area-id> default-cost <cost>
```
`no-summary`: configures totally stub area
`default-cost`: set OSPF cost of Type 3 default route into stub

### NSSA
```text
(config-router)# area <area-id> nssa
(config-router)# area <area-id> nssa no-summary
(config-router)# area <area-id> nssa default-information-originate [metric <metric>] [metric-type {1 | 2}]
```
`no-summary`: configures totally NSSA area
`nssa default-information-originate`: Generate a Type 7 default route in a standard NSSA ABR

### Summarization
```text
(config-router)# area <area-id> range <network> <mask> [not-advertise]
```
Configure summarization on the ABR that connects the source area to Area 0
- The area ID identifies the area containing the component routes
- ABR advertises the summary as a Type 3 LSA toward other areas
- `not-advertise`: suppress every type 3 advertisement

### Interarea Filtering
```text
(config-router)# area <area-id> filter-list prefix <prefix-list-name> {in | out}
```
Filter Type 3 LSAs on an ABR with a prefix list
- `in` filters prefixes advertised into the specified area from other areas
- `out` filters prefixes advertised from the specified area to other areas

## External Routes and ASBRs
### Redistribution
```text
(config-router)# redistribute <source-protocol> [<process-id-or-as-number>] [subnets] [metric <metric>] [metric-type {1 | 2}] [route-map <route-map-name>]
(config-router)# redistribute connected subnets [route-map <route-map-name>]
```
- `connected`: imports eligible connected prefixes not already advertised as internal OSPF routes and makes the router an ASBR
- `subnets`: use when the source includes classless prefixes
- `route-map`: limits imported routes and can set their OSPF attributes

### External Summarization
```text
(config-router)# summary-address <network> <mask>
```
Summarize redistributed external routes on the ASBR

### Default Route Origination
```text
(config-router)# default-information originate [always] [metric <metric>] [metric-type {1 | 2}] [route-map <route-map-name>]
```
Originate an external default route from an ASBR
- Without `always`, a default route must already exist in the local routing table
- Not ABR generated Type 3 Default Route

## OSPF Interfaces
```text
(config-if)# ip ospf cost <cost>
(config-if)# ip ospf <process-id> area <area-id>
(config-if)# ip ospf network {broadcast | point-to-point | non-broadcast | point-to-multipoint}
(config-if)# ip ospf {hello-interval | dead-interval} <seconds>
```

## OSPFv2 Authentication
```text
(config-if)# ip ospf authentication
(config-if)# ip ospf authentication-key <key>
(config-if)# ip ospf authentication message-digest
(config-if)# ip ospf message-digest-key <key-id> md5 <key>
```

The first pair configures legacy clear-text authentication
The second pair configures MD5 authentication; the key ID and key must match between neighbors

## OSPFv3
```text
# show ospfv3 [<process-id>]
# show ospfv3 [<process-id>] neighbor [detail]
# show ospfv3 [<process-id>] interface [<interface-name>]
# show ospfv3 [<process-id>] database
# show ipv6 route ospf
# clear ospfv3 [<process-id>] process
```

```text
(config)# ipv6 unicast-routing
(config)# router ospfv3 <process-id>
(config-router)# router-id <router-id>
(config-router)# address-family {ipv4 | ipv6} unicast
(config)# interface <interface-name>
(config-if)# ipv6 enable
(config-if)# ospfv3 <process-id> {ipv4 | ipv6} area <area-id>
```

```text
(config-if)# ospfv3 [<process-id>] cost <cost>
(config-if)# ospfv3 [<process-id>] network {broadcast | point-to-point | non-broadcast | point-to-multipoint [non-broadcast]}
```

```text
(config-router)# area <area-id> range <ipv6-prefix>/<prefix-length>
```

This syntax lets OSPFv3 carry IPv4, IPv6, or both unicast address families
IPv6 must be enabled on the link because OSPFv3 still uses IPv6 link-local
control packets

### Authentication
```text
(config-if)# ospfv3 authentication ipsec spi <spi> {md5 | sha1} [<key-encryption-type>] <key>
```

This configures IPsec authentication without encryption
Neighbors must use the same SPI, algorithm, and key. An MD5 key contains 32
hexadecimal digits; a SHA-1 key contains 40

## Local RIB Filtering
```text
(config-router)# distribute-list <acl-name-or-number> in [<interface-name>]
(config-router)# distribute-list prefix <prefix-list-name> in [<interface-name>]
(config-router)# distribute-list route-map <route-map-name> in
```

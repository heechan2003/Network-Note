---
type: command
domain: networking
status: reviewed
concepts:
  - "[[Cybersecurity/Defensive Controls/Access Control Lists (ACLs)|access control lists]]"
---

# ACL (Cisco IOS)

## Verification
```text
# sh access-lists
# sh ipv6 access-list
# sh vlan access-map
# sh vlan filter
```

## Numbered ACLs
### Standard
- `(config)# access-list <acl-number> {deny | permit | remark} [<ip-address>] [<wildcard-mask>]`

```text
(config)# access-list <acl-number> permit any
```

### Extended
- `(config)# access-list <acl-number> {permit | deny} <protocol> <source> <destination>`

## Named ACLs
### Standard
```text
(config)# ip access-list standard <acl-name-or-number>
(config-std-nacl)# [<sequence-number>] {deny | permit} {host <source-ip> | <source-ip> <wildcard-mask> | any}
```
`(config-std-nacl)# no <sequence-number>`: delete an entry from the ACL

### Extended
```text
(config)# ip access-list extended <acl-name-or-number>
(config-ext-nacl)# [<sequence-number>] {permit | deny} <protocol> <source> [<source-port>] <destination> [<destination-port>] [<options>]
```
- `(config-ext-nacl)# no <sequence-number>`: delete an entry from the ACL

Available single-port operators are `eq`, `gt`, `lt`, and `neq`
```text
(config-ext-nacl)# {eq | gt | lt | neq} <port>
(config-ext-nacl)# range <start-port> <end-port>
```

## Resequencing
- `(config)# ip access-list resequence <acl-name-or-number> <starting-sequence-number> <increment>`

## VACLs
```text
(config)# vlan access-map [<map-name>] [<sequence-number>]
(config-access-map)# match ip address <acl-name-or-number>
(config-access-map)# match mac address <acl-name>
(config-access-map)# action {forward | drop}
(config)# vlan filter <map-name> vlan-list <vlan-list>
```
- `permit` in the matched ACL: packet matched and `action` is applied
- `deny`: no match, next sequence is checked

### MAC ACLs
```text
(config)# mac access-list extended <acl-name>
(config-ext-macl)# {permit | deny} <source-mac> <destination-mac> [<protocol>]
```

## Interface ACLs
`(config-if)# ip access-group <acl-name-or-number> {out | in}`
apply an ACL to an interface
- On a Layer 2 switch port: PACL / `in` only on older platforms; `in` or `out` on Catalyst 9000

## IPv6 ACLs
```text
(config)# ipv6 access-list <acl-name>
(config-ipv6-acl)# [sequence <sequence-number>] {permit | deny} <protocol> {<source-prefix> | host <source-ip> | any} [<source-port>] {<destination-prefix> | host <destination-ip> | any} [<destination-port>]
(config-if)# ipv6 traffic-filter <acl-name> {in | out}
```
IPv6 ACLs are named only: addresses use prefix length instead of a wildcard mask

Implicit entries at the end
- `permit icmp any any nd-na`
- `permit icmp any any nd-ns`
- `deny ipv6 any any`
Explicit `deny ipv6 any any` matches before the implicit Neighbor Discovery permits so permit NS/NA explicitly above it

## Time-based ACLs
```text
(config)# time-range <range-name>
(config-time-range)# periodic <day-of-week> <hh:mm> to <day-of-week> <hh:mm>
(config-time-range)# absolute [start <hh:mm> <date>] [end <hh:mm> <date>]
(config-ext-nacl)# [<sequence-number>] {permit | deny} <protocol> <source> <destination> time-range <range-name>
```

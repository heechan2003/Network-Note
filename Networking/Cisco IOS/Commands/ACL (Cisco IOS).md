---
type: command
domain: networking
status: reviewed
---

# ACL (Cisco IOS)
Cisco IOS commands for [[Cybersecurity/Defensive Controls/Access Control Lists (ACLs)|access control lists]].

## Verification
```text
# sh access-lists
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

## VLAN ACLs
```text
(config)# vlan access-map [<map-name>] [<sequence-number>]
(config-access-map)# match ip address <acl-name-or-number>
(config-access-map)# match mac address <acl-name>
(config-access-map)# action {forward | drop}
(config)# vlan filter <map-name> vlan-list <vlan-list>
```

### MAC ACLs
```text
(config)# mac access-list extended <acl-name>
(config-ext-macl)# {permit | deny} <source-mac> <destination-mac> [<protocol>]
```

## Interface ACLs
`(config-if)# ip access-group <acl-name-or-number> {out | in}`
apply an ACL to an interface

## Time-based ACLs
```text
(config)# time-range <range-name>
(config-time-range)# periodic <day-of-week> <hh:mm> to <day-of-week> <hh:mm>
(config-time-range)# absolute [start <hh:mm> <date>] [end <hh:mm> <date>]
(config-ext-nacl)# [<sequence-number>] {permit | deny} <protocol> <source> <destination> time-range <range-name>
```

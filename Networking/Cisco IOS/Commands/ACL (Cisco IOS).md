---
type: command
domain: networking
status: reviewed
---

# ACL (Cisco IOS)
## Verification
```text
# sh access-lists
# sh vlan access-map
# sh vlan filter
```

## Numbered ACLs
### Standard
- `(config)# access-list <acl-number> {deny | permit | remark} [<ip-address>] [<wildcard-mask>]`:
  configure standard numbered ACL `<acl-number>`

```text
(config)# access-list <acl-number> permit any
```

This is an explicit catch-all permit. Every ACL already has an implicit deny at
the end; adding `permit any` makes that implicit deny unreachable.

### Extended
- `(config)# access-list <acl-number> {permit | deny} <protocol> <source> <destination>`: configure an
  extended ACL

## Named ACLs
### Standard
- `(config)# ip access-list standard <acl-name-or-number>`: enter standard named ACL
  configuration mode

```text
(config-std-nacl)# [<sequence-number>] {deny | permit} {host <source-ip> | <source-ip> <wildcard-mask> | any}
```
- `(config-std-nacl)# no <sequence-number>`: delete an entry from the ACL

### Extended
- `(config)# ip access-list extended <acl-name-or-number>`: enter extended named ACL
  configuration mode

```text
(config-ext-nacl)# [<sequence-number>] {permit | deny} <protocol> <source> [<source-port>] <destination> [<destination-port>] [<options>]
```

Available single-port operators are `eq`, `gt`, `lt`, and `neq`.

```text
(config-ext-nacl)# {eq | gt | lt | neq} <port>
(config-ext-nacl)# range <start-port> <end-port>
```
- `(config-ext-nacl)# no <sequence-number>`: delete an entry from the ACL

## Resequencing
- `(config)# ip access-list resequence <acl-name-or-number> <starting-sequence-number> <increment>`: resequence
  ACE entry numbers

## VLAN ACLs
- `(config)# vlan access-map [<map-name>] [<sequence-number>]`: create a VLAN access map
- `(config-access-map)# match ip address <acl-name-or-number>`: match traffic using an IP ACL
- `(config-access-map)# action {forward | drop}`: select the action for matched traffic
- `(config)# vlan filter <map-name> vlan-list <vlan-list>`: apply a VACL to VLANs

## Interface ACLs
- `(config-if)# ip access-group <acl-name-or-number> {out | in}`: apply an ACL to an interface

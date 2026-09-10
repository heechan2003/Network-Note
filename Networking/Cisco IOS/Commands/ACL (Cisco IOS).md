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
- `(config)# access-list <acl-number> {deny | permit | remark} [<ip-address>] [<wildcard-mask>]`

```text
(config)# access-list <acl-number> permit any
```

### Extended
- `(config)# access-list <acl-number> {permit | deny} <protocol> <source> <destination>`

## Named ACLs
### Standard
- `(config)# ip access-list standard <acl-name-or-number>`

```text
(config-std-nacl)# [<sequence-number>] {deny | permit} {host <source-ip> | <source-ip> <wildcard-mask> | any}
```
- `(config-std-nacl)# no <sequence-number>`: delete an entry from the ACL

### Extended
- `(config)# ip access-list extended <acl-name-or-number>`

```text
(config-ext-nacl)# [<sequence-number>] {permit | deny} <protocol> <source> [<source-port>] <destination> [<destination-port>] [<options>]
```

Available single-port operators are `eq`, `gt`, `lt`, and `neq`

```text
(config-ext-nacl)# {eq | gt | lt | neq} <port>
(config-ext-nacl)# range <start-port> <end-port>
```
- `(config-ext-nacl)# no <sequence-number>`: delete an entry from the ACL

## Resequencing
- `(config)# ip access-list resequence <acl-name-or-number> <starting-sequence-number> <increment>`

## VLAN ACLs
- `(config)# vlan access-map [<map-name>] [<sequence-number>]`
- `(config-access-map)# match ip address <acl-name-or-number>`
- `(config-access-map)# action {forward | drop}`
- `(config)# vlan filter <map-name> vlan-list <vlan-list>`

## Interface ACLs
`(config-if)# ip access-group <acl-name-or-number> {out | in}`
apply an ACL to an interface

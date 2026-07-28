---
type: command
domain: networking
status: imported
---

# ACL (Cisco IOS)

```text
sh access-lists  
sh vlan access-map  
sh vlan filter
```
 
// Global Configuration Mode
 
```text
access-list acl-num {deny | permit | remark} [ip-address] [wildcard-mask]: Configure Standard numbered ACL of acl-num
```

```text
access-list <acl-number> permit any
```

This is an explicit catch-all permit. Every ACL already has an implicit deny at
the end; adding `permit any` makes that implicit deny unreachable.
 
```text
access-list acl-num [permit | deny] protocol src-ip dest-ip: configure extended ACL
```
 
```text
ip access-list standard {acl-name | acl-number}: enter standard name ACL config mode
```
 
```text
ip access-list extended {acl-name | acl-number}: enter extended ACL configuration mode
```
 
```text
ip access-list resequence acl-num starting-seq-num increment: resequence ACE entry numbers
```
 
```text
vlan access-map [map-name] [seq-num]: create VLAN access map
```
 
```text
match ip address {acl-name | acl-num}: Match traffic using an IP ACL
```
 
```text
action {forward | drop}: Action for matched traffic
```
 
```text
vlan filter map-name vlan-list [vlan-list]: Apply VACL to VLAN(s)
```
 
```text
// Interface Configuration Mode
```
 
```text
ip access-group acl-num {out | in}: Add interface to acl group
```
 
// Name ACL config mode
 
```text
[seq-num] {deny | permit} {host <source-ip> | <source-ip> <wildcard-mask> | any}
```
 
```text
[seq-num] {permit | deny} <protocol> <source> [source-port] <destination> [destination-port] [options]
```

- ```text
    TCP/UDP port operator: {eq | gt | lt | neq} <port>
    ```
    
    ```text
    eq
    ```
    
    ```text
    gt
    ```
    
    ```text
    lt
    ```
    
    ```text
    neq
    ```
    
    ```text
    range port-num port-num
    ```
    
 
```text
no entry-num: Delete entry from the ACL
```

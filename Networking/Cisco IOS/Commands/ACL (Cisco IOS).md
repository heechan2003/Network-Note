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
access-list acl-num permit any: configure last as implicit deny
```
 
```text
access-list acl-num [permit | deny] protocol src-ip dest-ip: configure extended ACL
```
 
```text
ip access-list standard {acl-name | acl-number}: enter standard name ACL config mode
```
 
```text
ip access-list extended {acl-name | acl-number}: enter extedned name ACL config mode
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
[seq-num] {deny | permit} ip wildcard-mask: configure ACE in standard named ACL
```
 
```text
[seq-num] {permit | deny} protocol src-ip [option] host dest-ip [option]: configure ACE in extended named ACL
```

- ```text
    tcp/udp protocol: [sign] port-number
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

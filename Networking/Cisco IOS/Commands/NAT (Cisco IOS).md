---
type: command
domain: networking
status: imported
---

# NAT (Cisco IOS)

```text
sh ip nat translations: nat table  
clear ip nat translation *: clear nat table  
sh ip nat statistics
```
 
// Global Configuration Mode  
ip nat inside source static iniside-local-ip inside-global-ip: Configure one-to-one IP addr mapping
 
```text
ip nat pool pool-name pool-start-ip-addr pool-end-ip-addr prefix-length length: configurate dynamic nat pool
```
 
```text
ip nat inside source list acl-num pool pool-name [overload]: Map ACL to the pool
```

```text
overload: PAT enabled instead of dynamic NAT
```
 
```text
ip nat inside source list acl-num interface int-name overload: Confiugre PAT by mapping ACL to interface
```
 
// Interface Configuration Mode  
ip nat inside: define inside interface connected to the internal network  
ip nat outside: outside interface connected to external network

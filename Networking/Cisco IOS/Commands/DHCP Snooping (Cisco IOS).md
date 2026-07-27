---
type: command
domain: networking
status: imported
---

# DHCP Snooping (Cisco IOS)

```text
sh ip dhcp snooping binding
```
 
// Global Configuration Mode  
ip dhcp snooping: enable dhcp snooping  
ip dhcp snooping vlan vlan-num: enable dhcp snooping

```text
Require both above commands to enable dhcp snooping
```
 
```text
no ip dhcp snooping information option: disable DHCP msg option 82 tagging
```
 
// Interface Configuration Mode  
ip dhcp snooping trust: Convert port to trusted interface
 
```text
ip dhcp snooping limit rate number: configurate the rate DHCP messages are allowed to the interface
```

```text
limit crossed: interface becomes err-disabled
```

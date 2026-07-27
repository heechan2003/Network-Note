```
sh ip dhcp snooping binding
```
 
// Global Configuration Mode  
ip dhcp snooping: enable dhcp snooping  
ip dhcp snooping vlan vlan-num: enable dhcp snooping

```
Require both above commands to enable dhcp snooping
```
 
```
no ip dhcp snooping information option: disable DHCP msg option 82 tagging
```
 
// Interface Configuration Mode  
ip dhcp snooping trust: Convert port to trusted interface
 
```
ip dhcp snooping limit rate number: configurate the rate DHCP messages are allowed to the interface
```

```
limit crossed: interface becomes err-disabled
```
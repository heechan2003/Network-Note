```
sh vlan brief
```

```
Vlan Name
```

```
Status
```

```
Ports
```

```
Vlan 1: default vlan
```

```
1002, 1003, 1004, 1005 / default vlan, cannot be deleted
```

```
0, 4095 vlans reserved and can't be used
```
 
```
sh vlan [options]
```

```
private-vlan
```

```
remote-span
```
 
```
sh interfaces trunk
```

```
Port
```

```
Mode
```

```
Encapsulation (dot1q or ISL)
```

```
Status
```

```
Native VLAN
```
 
```
sh vtp status  
sh vtp devices  
sh spanning-tree mst configuration
```
 
// Interface Range Configuration Mode  
sw mode [options]

```
access
```

```
trunk
```

```
dynamic
```
 
```
// Voice Mode  
sw voice vlan vlan-num: Create Voice vlan
```

```
Traffic from IP phone will be tagged
```
 
// Access Mode  
sw access vlan [vlan-number]: Create VLAN on interfaces
 
// Trunk Mode  
sw trunk encapsulation dot1q  
sw trunk native vlan [vlan-number]: change native vlan  
sw trunk allowed vlan [options]  
vlan-numbers: allow vlans on the interface  
add: allow vlan that doesn't exist  
remove: remove from allowed vlan  
all: allow all vlan / defualt of trunk
 
```
// Global Configuration Mode
```
 
```
vlan [vlan-number]: Enter VLAN configuration mode  
int vlan [vlan-number]: SVI configuration on VLAN
```
 
```
vtp version [2 | 3]
```
 
```
vtp mode [options] [vlan | mst]: enable vtp
```

```
server
```

```
client
```

```
transparent
```

```
off: vtp version 3, disables vtp / doesn't participate
```
 
```
vtp primary [option]: set vtp primary feature
```

```
mst
```

```
vlan
```
 
```
vtp domain domain-name: change domain name
```
 
```
vtp password [password] [hidden]: set vtp password
```
 
```
// VLAN Configuration Mode
```
 
```
name [vlan-name]: configure name for VLAN
```
 
```
// Subinterface Configuration Mode
```
 
```
encapsulation [trunk-mode] [vlan-number]  
encapsulation [trunk-mode] [vlan-number] native: Configure native VLAN on a router
```
 
// Native VLAN configuration on default interface

![interface GigabitEthernet00 ip address 192.168.1.6...](Exported%20image%2020260724103134-0.png)
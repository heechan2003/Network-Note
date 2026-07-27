---
type: command
domain: networking
status: imported
---

# VLAN (Cisco IOS)

```text
sh vlan brief
```

```text
Vlan Name
```

```text
Status
```

```text
Ports
```

```text
Vlan 1: default vlan
```

```text
1002, 1003, 1004, 1005 / default vlan, cannot be deleted
```

```text
0, 4095 vlans reserved and can't be used
```
 
```text
sh vlan [options]
```

```text
private-vlan
```

```text
remote-span
```
 
```text
sh interfaces trunk
```

```text
Port
```

```text
Mode
```

```text
Encapsulation (dot1q or ISL)
```

```text
Status
```

```text
Native VLAN
```
 
```text
sh vtp status  
sh vtp devices  
sh spanning-tree mst configuration
```
 
// Interface Range Configuration Mode  
sw mode [options]

```text
access
```

```text
trunk
```

```text
dynamic
```
 
```text
// Voice Mode  
sw voice vlan vlan-num: Create Voice vlan
```

```text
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
 
```text
// Global Configuration Mode
```
 
```text
vlan [vlan-number]: Enter VLAN configuration mode  
int vlan [vlan-number]: SVI configuration on VLAN
```
 
```text
vtp version [2 | 3]
```
 
```text
vtp mode [options] [vlan | mst]: enable vtp
```

```text
server
```

```text
client
```

```text
transparent
```

```text
off: vtp version 3, disables vtp / doesn't participate
```
 
```text
vtp primary [option]: set vtp primary feature
```

```text
mst
```

```text
vlan
```
 
```text
vtp domain domain-name: change domain name
```
 
```text
vtp password [password] [hidden]: set vtp password
```
 
```text
// VLAN Configuration Mode
```
 
```text
name [vlan-name]: configure name for VLAN
```
 
```text
// Subinterface Configuration Mode
```
 
```text
encapsulation [trunk-mode] [vlan-number]  
encapsulation [trunk-mode] [vlan-number] native: Configure native VLAN on a router
```
 
// Native VLAN configuration on default interface

![[Attachments/Networking/VLAN (Cisco IOS)/Exported image 20260724103134-0.png|interface GigabitEthernet00 ip address 192.168.1.6...]]

---
type: command
domain: networking
status: imported
---

# Interfaces (Cisco IOS)

```text
sh ip int brief: show interface briefs of device
```

```text
interface
```

```text
IP-Address
```

```text
Method
```

- ```text
    Status: : Layer 1 status / cable plugged
    ```
    
    - ```text
        administratively down: interface disabled
        ```
        
        ```text
        Switch: administratively up by default
        ```
        
        - ```text
            Router: administratively down by default
            ```
            
            ```text
            no shut to enable them
            ```
            

```text
Protocol: Layer 2 status
```
 
```text
sh int [interface-name]: show detailed information of interface
```

```text
Runts: frames smaller than minimum size (64bytes)
```

```text
Giants: frames larger than the maximum size (1518 bytes)
```

```text
CRC: frames that failed the CRC check (in the Ethernet FCS trailer)
```

```text
Frame: frames that have an incorrect format
```

```text
Input errors: total various counters
```

```text
Output erros: frames that switch sent, but failed
```

```text
Reliability: Increased due to cable type mismatch
```
 
```text
sh ip int status
```

```text
Interface
```

```text
Description / Name
```

```text
Status
```

```text
Vlan
```

```text
Duplex
```

```text
Speed
```

```text
Type
```
 
// Global Configuration Mode
 
```text
ip routing: Enable Layer 3 Routing on a switch  
int [option] [interface-name]: enter interface configuration mode of the interface
```

```text
l: create loopback interface
```

```text
tunnel tunnel-num: create tunnel interface
```

```text
// OSPF routing between tunnels must not include the physical interface in the network
```

```text
tunnel source interface-name
```

```text
tunnel destination ip-addr
```

```text
// Inteface Configuration Mode
```
 
```text
vlan vlan-num: SVI
```

```text
int range [interface-type], [start-number] - [end-number]: enter interface range configuration mode  
default int [interface-name]: configure to default
```
 
// Interface configuration Mode
 
```text
ip add [ip-address] [net-mask]: assign ip to interface  
no shut: enable interface  
desc [description]: add description to current interface  
speed [10 | 100 | auto]: configure 10Mbps, 100Mbps, Auto speed  
duplex [full | half | auto]: configure full, half, auto duplex  
no switchport: Configures the interface as a routed port (Layer 3 Port)  
ip mtu [mtu-length]: Configure MTU settings in bytes
```

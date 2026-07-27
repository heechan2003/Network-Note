```
sh ip int brief: show interface briefs of device
```

```
interface
```

```
IP-Address
```

```
Method
```

- ```
    Status: : Layer 1 status / cable plugged
    ```
    
    - ```
        administratively down: interface disabled
        ```
        
        ```
        Switch: administratively up by default
        ```
        
        - ```
            Router: administratively down by default
            ```
            
            ```
            no shut to enable them
            ```
            

```
Protocol: Layer 2 status
```
 
```
sh int [interface-name]: show detailed information of interface
```

```
Runts: frames smaller than minimum size (64bytes)
```

```
Giants: frames larger than the maximum size (1518 bytes)
```

```
CRC: frames that failed the CRC check (in the Ethernet FCS trailer)
```

```
Frame: frames that have an incorrect format
```

```
Input errors: total various counters
```

```
Output erros: frames that switch sent, but failed
```

```
Reliability: Increased due to cable type mismatch
```
 
```
sh ip int status
```

```
Interface
```

```
Description / Name
```

```
Status
```

```
Vlan
```

```
Duplex
```

```
Speed
```

```
Type
```
 
// Global Configuration Mode
 
```
ip routing: Enable Layer 3 Routing on a switch  
int [option] [interface-name]: enter interface configuration mode of the interface
```

```
l: create loopback interface
```

```
tunnel tunnel-num: create tunnel interface
```

```
// OSPF routing between tunnels must not include the physical interface in the network
```

```
tunnel source interface-name
```

```
tunnel destination ip-addr
```

```
// Inteface Configuration Mode
```
 
```
vlan vlan-num: SVI
```

```
int range [interface-type], [start-number] - [end-number]: enter interface range configuration mode  
default int [interface-name]: configure to default
```
 
// Interface configuration Mode
 
```
ip add [ip-address] [net-mask]: assign ip to interface  
no shut: enable interface  
desc [description]: add description to current interface  
speed [10 | 100 | auto]: configure 10Mbps, 100Mbps, Auto speed  
duplex [full | half | auto]: configure full, half, auto duplex  
no switchport: Configures the interface as a routed port (Layer 3 Port)  
ip mtu [mtu-length]: Configure MTU settings in bytes
```
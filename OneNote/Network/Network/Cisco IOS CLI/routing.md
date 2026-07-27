```
sh ip route: view routing table
```

- ```
    L - Local: A route to the actual IP address configured on the interface, /32
    ```
    
    ```
    Local Route: Keep the packet, don't forward
    ```
    

```
C - Connected: A route to the network the interface is connected to
```

- ```
    S - Static: Static route configured
    ```
    
    ```
    [Administrative Distance / Metric]
    ```
    

```
O - OSPF configured route
```
 
```
sh ip protocol: show routing protocol being used
```

- ```
    Router ID
    ```
    
    ```
    Manual configuration
    ```
    
    ```
    Highest IP add on loopback interface
    ```
    
    ```
    Highest IP address on physical interface
    ```
    
 
```
router [protocol] [process-id]: configure protocol for router
```

```
rip
```

```
eigrp
```

```
ospf
```
 
```
clear ip ospf process
```
 
```
sh ip ospf neighbor  
sh ip ospf int [interface-name]  
sh ip ospf database
```
 
// Global Configuration Mode
 
```
ip route [dest-ip-address] [netmask] [next-hop]: Configure static route  
ip route [dest-ip-address] [netmask] [exit-interface]: Proxy ARP used to configure next hop of specific network interface  
ip route [dest-ip-address] [netmask] [exit-interface] [next-hop]: Configure static route on specific network interface  
ip route [dest-ip-address] [netmask] [next-hop] [distance-metric]:
```

```
Default AD if distance-metric not specified
```
 
```
clear ip route *: Clear all dynamic routes
```

```
Flushes its table and recalculates paths
```

```
clear ip route [ip-address]: Clear routes for specific address
```
 
// Router Configuration Mode
 
```
router-id [router-id]: Manually configure router id
```
 
```
auto-summary: Automatically converts advertised networks to classful networks
```

```
RIPv1: kept on by default, disable it when configuring protocol via no
```
 
```
network [ip-address] [wildcard-mask] \<option\>: look for interfaces with an IP address that is in the specified range / classful if subnet mask is not specified
```

```
area [area-number]: Activate OSPF on the interface in the specified area. Router will try to become OSPF neighbors with other OSPF-activated neighbor routers
```
 
```
passive-interface [interface-id]: Tells the router to stop sending advertisements to specified interface
```

```
default: replaced with interface-id, set all interfaces to passiver-interface
```
 
```
maximum-paths [path-number]: Configure maximum paths for router
```
 
```
default-information originate: Inject and advertise a default route into a dynamic routing protocol
```

```
OSPF, Default route 0.0.0.0 0.0.0.0 must be configured
```
 
```
auto-cost reference-bandwidth [bandwidth]: Configurate reference bandwidth
```

```
usually greater than fastest link in the network
```

- ```
    Cost = reference bandwidth (default 100) / interface bandwidth
    ```
    
    ```
    Any Cost lower than 1 is rounded up to 1
    ```
    
 
// Interface Configuration Mode
 
```
ip ospf cost [cost]: Configure cost on the interface  
ip ospf [proccess-id] area [area-id]: activate OSPF directly on interface  
ip ospf network [option]: change interface ospf link type
```

```
point-to-point: serial
```

```
broadcast: ethernet
```
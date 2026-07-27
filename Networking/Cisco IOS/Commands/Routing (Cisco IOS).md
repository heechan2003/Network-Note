---
type: command
domain: networking
status: imported
---

# Routing (Cisco IOS)

```text
sh ip route: view routing table
```

- ```text
    L - Local: A route to the actual IP address configured on the interface, /32
    ```
    
    ```text
    Local Route: Keep the packet, don't forward
    ```
    

```text
C - Connected: A route to the network the interface is connected to
```

- ```text
    S - Static: Static route configured
    ```
    
    ```text
    [Administrative Distance / Metric]
    ```
    

```text
O - OSPF configured route
```
 
```text
sh ip protocol: show routing protocol being used
```

- ```text
    Router ID
    ```
    
    ```text
    Manual configuration
    ```
    
    ```text
    Highest IP add on loopback interface
    ```
    
    ```text
    Highest IP address on physical interface
    ```
    
 
```text
router [protocol] [process-id]: configure protocol for router
```

```text
rip
```

```text
eigrp
```

```text
ospf
```
 
```text
clear ip ospf process
```
 
```text
sh ip ospf neighbor  
sh ip ospf int [interface-name]  
sh ip ospf database
```
 
// Global Configuration Mode
 
```text
ip route [dest-ip-address] [netmask] [next-hop]: Configure static route  
ip route [dest-ip-address] [netmask] [exit-interface]: Proxy ARP used to configure next hop of specific network interface  
ip route [dest-ip-address] [netmask] [exit-interface] [next-hop]: Configure static route on specific network interface  
ip route [dest-ip-address] [netmask] [next-hop] [distance-metric]:
```

```text
Default AD if distance-metric not specified
```
 
```text
clear ip route *: Clear all dynamic routes
```

```text
Flushes its table and recalculates paths
```

```text
clear ip route [ip-address]: Clear routes for specific address
```
 
// Router Configuration Mode
 
```text
router-id [router-id]: Manually configure router id
```
 
```text
auto-summary: Automatically converts advertised networks to classful networks
```

```text
RIPv1: kept on by default, disable it when configuring protocol via no
```
 
```text
network [ip-address] [wildcard-mask] \<option\>: look for interfaces with an IP address that is in the specified range / classful if subnet mask is not specified
```

```text
area [area-number]: Activate OSPF on the interface in the specified area. Router will try to become OSPF neighbors with other OSPF-activated neighbor routers
```
 
```text
passive-interface [interface-id]: Tells the router to stop sending advertisements to specified interface
```

```text
default: replaced with interface-id, set all interfaces to passiver-interface
```
 
```text
maximum-paths [path-number]: Configure maximum paths for router
```
 
```text
default-information originate: Inject and advertise a default route into a dynamic routing protocol
```

```text
OSPF, Default route 0.0.0.0 0.0.0.0 must be configured
```
 
```text
auto-cost reference-bandwidth [bandwidth]: Configurate reference bandwidth
```

```text
usually greater than fastest link in the network
```

- ```text
    Cost = reference bandwidth (default 100) / interface bandwidth
    ```
    
    ```text
    Any Cost lower than 1 is rounded up to 1
    ```
    
 
// Interface Configuration Mode
 
```text
ip ospf cost [cost]: Configure cost on the interface  
ip ospf [proccess-id] area [area-id]: activate OSPF directly on interface  
ip ospf network [option]: change interface ospf link type
```

```text
point-to-point: serial
```

```text
broadcast: ethernet
```

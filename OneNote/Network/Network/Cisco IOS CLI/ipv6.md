// Global Configuration Mode
 
```
ipv6 unicast-routing: uses ipv6  
sh ipv6 int brief: Ipv6 interface details
```

```
Link-Local Addresses: First ipv6 address
```
 
```
ipv6 route destination/prefix-length {next-hop | exit-interface [next-hop]} [ad]: Configure IPv6 static route
```

```
Directly attached static route: Only the exit interface specified / Doesn't work on Ethernet
```

```
Recursive static route: Only the next hop is specified
```

```
Fully specified static route: Both exit interface and next hop specified
```
 
```
sh ipv6 neighbor: Show neighbor routers
```
 
```
//Interface Configuration Mode
```
 
```
ipv6 address destination/prefix-length [option]: ipv6 to interface
```

```
eui-64: configure eui-64 identifier
```
 
```
ipv6 enable: Enable ipv6 on interface
```
 
```
ipv6 add autoconfig: Device uses NDP to learn the prefix used on the local link
```
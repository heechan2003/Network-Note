---
type: command
domain: networking
status: imported
---

# IPv6 (Cisco IOS)

// Global Configuration Mode
 
```text
ipv6 unicast-routing: uses ipv6  
sh ipv6 int brief: Ipv6 interface details
```

```text
Link-Local Addresses: First ipv6 address
```
 
```text
ipv6 route destination/prefix-length {next-hop | exit-interface [next-hop]} [ad]: Configure IPv6 static route
```

```text
Directly attached static route: Only the exit interface specified / Doesn't work on Ethernet
```

```text
Recursive static route: Only the next hop is specified
```

```text
Fully specified static route: Both exit interface and next hop specified
```
 
```text
sh ipv6 neighbor: Show neighbor routers
```
 
```text
//Interface Configuration Mode
```
 
```text
ipv6 address destination/prefix-length [option]: ipv6 to interface
```

```text
eui-64: configure eui-64 identifier
```
 
```text
ipv6 enable: Enable ipv6 on interface
```
 
```text
ipv6 add autoconfig: Device uses NDP to learn the prefix used on the local link
```

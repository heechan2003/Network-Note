---
type: command
domain: networking
status: imported
---

# IPv6 (Cisco IOS)

// Global Configuration Mode
 
```text
ipv6 unicast-routing: enable IPv6 packet forwarding
show ipv6 interface brief: summarize IPv6 interface status and addresses
```

```text
An IPv6-enabled interface has a link-local address, whether generated
automatically or configured manually.
```
 
```text
ipv6 route destination/prefix-length {next-hop | exit-interface [next-hop]} [ad]: Configure IPv6 static route
```

```text
Exit-interface-only static route: Suitable for a point-to-point interface.
Avoid it on multiaccess Ethernet unless the intended neighbor-resolution
behavior is understood.
```

```text
Recursive static route: Only the next hop is specified
```

```text
Fully specified static route: Both exit interface and next hop specified
```
 
```text
show ipv6 neighbors: show the IPv6 neighbor cache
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
ipv6 enable: enable IPv6 processing and generate a link-local address
```
 
```text
ipv6 address autoconfig: configure an address from prefixes advertised in
Router Advertisements
```

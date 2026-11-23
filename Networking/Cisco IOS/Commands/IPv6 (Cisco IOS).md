---
type: command
domain: networking
status: reviewed
concepts:
  - "[[Networking/Layer 3/IPv6|IPv6]]"
---

# IPv6 (Cisco IOS)

## Forwarding
- `(config)# ipv6 unicast-routing`: enable IPv6 packet forwarding

An IPv6-enabled interface has a link-local address, whether generated
automatically or configured manually.

## Static Routes
- `(config)# ipv6 route <destination-prefix> {<next-hop> | <exit-interface> [<next-hop>]} [<administrative-distance>]`: configure an IPv6 static route

Exit-interface-only static route: Suitable for a point-to-point interface.
Avoid it on multiaccess Ethernet unless the intended neighbor-resolution
behavior is understood.

Recursive static route: Only the next hop is specified

Fully specified static route: Both exit interface and next hop specified

## Verification
- `# show ipv6 interface brief`: summarize IPv6 interface status and addresses
- `# show ipv6 interface <interface-name>`: show interface IPv6 detail, including how Router Advertisements tell hosts to obtain addresses and other configuration
- `# show ipv6 neighbors`: show the IPv6 neighbor cache

## Interface Addressing
- `(config-if)# ipv6 address <prefix>/<prefix-length> [eui-64]`: configure an IPv6 address on the interface

Use the `eui-64` option to configure an EUI-64 interface identifier.
- `(config-if)# ipv6 enable`: enable IPv6 processing and generate a link-local address
- `(config-if)# ipv6 address autoconfig`: configure an address from prefixes advertised in Router Advertisements

## Router Advertisement Flags
```
(config-if)# ipv6 nd managed-config-flag
(config-if)# ipv6 nd other-config-flag
```
Router Advertisement M and O flags
---
type: command
domain: networking
status: reviewed
---

# NAT (Cisco IOS)
Cisco IOS commands for [[Networking/Layer 3/Network Address Translation (NAT)|NAT]].

## Verification
```text
# show ip nat [nvi] translations
# show ip nat [nvi] statistics
```

## Translation Removal
```text
# clear ip nat translation *
```
removes removable translation entries

## Interface Roles
```text
(config-if)# ip nat inside
(config-if)# ip nat outside
```

## Static NAT
```text
(config)# ip nat inside source static <inside-local-address> <inside-global-address>
(config)# ip nat outside source static <outside-global-address> <outside-local-address>
```
static one-to-one inside-source translation

### Port Forwarding (static PAT)
```text
(config)# ip nat inside source static {tcp | udp} <inside-local-address> <local-port> <inside-global-address> <global-port> [extendable]
(config)# ip nat inside source static {tcp | udp} <inside-local-address> <local-port> interface <interface-name> <global-port>
```
maps one protocol/port on the global address to an inside host, so a single public address can expose several internal servers
- `interface` : uses the address on that interface as the inside-global address
- `extendable` : lets several static entries share one inside-global address (different ports to different hosts, or dual-ISP redundancy)

## Dynamic NAT
```text
(config)# ip nat pool <pool-name> <start-address> <end-address> prefix-length <prefix-length>
```
creates an address pool for dynamic NAT

```text
(config)# ip nat {inside | outside} source list <acl-name-or-number> {pool <pool-name> | interface <interface-name>} [overload]
```

`list acl`: Source addresses eligible for NAT
no `overload`: matching inside-local addresses use addresses from the pool
- one-to-one temporary
`pool overload`: PAT, Multiple inside hosts share pool address using ports
`interface overload`: PAT using IP address configured on the interface

## Timers
```text
(config)# ip nat translation timeout <seconds>
```
overrides the per-protocol defaults below for simple (non-PAT) dynamic entries

Default idle timeouts (IOS XE):
- Simple dynamic entry (no overload): 24 hours
- PAT TCP entry: 7440 seconds
- PAT UDP entry: 300 seconds

## NAT Virtual Interface
```
(config-if-range)# ip nat enable
(config)# ip nat source static <local-ip> <global-ip>
(config)# ip nat source list <acl-name-or-number> {pool <pool-name> | interface <interface-name>} [overload]
```
---
type: command
domain: networking
status: draft
aliases:
  - FHRP (Cisco IOS)
  - FHRPs (Cisco IOS)
  - HSRP (Cisco IOS)
concepts:
  - "[[Networking/Layer 3/First Hop Redundancy Protocols|first hop redundancy protocols]]"
---

# First Hop Redundancy Protocols (Cisco IOS)

## HSRP
### Verification
```text
# sh standby [neighbors]
```

### Group Settings
```text
(config-if)# standby version 2
(config-if)# standby [<group-number>] ip [<ip-address>]
(config-if)# standby [<group-number>] ipv6 {autoconfig | <ipv6-address>}
(config-if)# standby [<group-number>] priority <priority>
(config-if)# standby [<group-number>] preempt [delay [minimum <seconds>] [reload <seconds>] [sync <seconds>]]
(config-if)# standby [<group-number>] timers [msec] <hello-interval> <hold-interval>
(config-if)# standby [<group-number>] name <name>
```

`preempt delay`: postpones taking over as active so the router's routing table can reconverge first avoiding black hole
- `minimum`: wait until the router has been up at least this long
- `reload`: wait this long after a reload specifically
- `sync`: wait for tracked object/protocol state to synchronize, or this long

`ipv6`: HSRPv2 IPv6 Gateway address
- `autoconfig`: derives the link-local virtual address from the HSRPv2 IPv6 virtual MAC via EUI-64, `FE80::5:73FF:FEA0:<group-number-in-hex>`
`timers`: configured in either 
- seconds: minimum 1s hello / 2s hold
- milliseconds: minimum 15ms hello / 50ms hold

### Authentication
```
(config-if)# standby [<group-number>] authentication text <plaintext-password>
(config-if)# standby [<group-number>] authentication md5 key-string [7] <key-value>
(config-if)# standby [<group-number>] authentication md5 key-chain <key-chain-name>
```
`md5`: Key-string (configured on interface) or Key-chain (named keychain configured separately, referenced on interface)
- `service-password-encryption` should be enable for type 7 key-string

### Object Tracking
```text
(config)# track <track-number> interface <interface-name> {line-protocol | ip routing}
(config-if)# standby [<group-number>] track <track-number> [decrement <priority-value> | shutdown]
```
- `line-protocol`: tracked object is up when the interface's line protocol is up
- `ip routing`: tracked object is up only when the line protocol is up, IP routing is enabled on the interface, and the interface has a known IP address
- `decrement`: lower the group's priority by the given value when the tracked object goes down; defaults to 10 if the keyword is omitted
- `shutdown`: take the group out of the election entirely (rather than just lowering priority) when the tracked object goes down

## VRRP
### Verification
```text
# show vrrp
```

### Group Settings
```text
(config-if)# vrrp <group-number> ip <virtual-ip-address>
(config-if)# vrrp <group-number> priority <priority>
(config-if)# vrrp <group-number> preempt [delay minimum <seconds>]
(config-if)# vrrp <group-number> timers advertise [msec] <interval>
(config-if)# vrrp <group-number> timers learn
```
`vrrp ip`: VRRPv2, IPv4 only
`timers learn`: backup router learns the advertise interval from the master's packets instead of needing it configured to match

### Object Tracking
```text
(config)# track <track-number> interface <interface-name> {line-protocol | ip routing}
(config-if)# vrrp <group-number> track <track-number> [decrement <priority-value>]
```
No `shutdown` option; VRRP tracking only decrements priority

### VRRPv3 (IOS XE)
```text
(config)# fhrp version vrrp v3
(config-if)# vrrp <group-number> address-family {ipv4 | ipv6}
(config-if-vrrp)# address <virtual-ip-address> primary
(config-if-vrrp)# priority <priority>
(config-if-vrrp)# preempt [delay minimum <seconds>]
```
IPv6 support via a per-address-family submode

## GLBP
### Verification
```text
# show glbp [brief]
```

### Group Settings
```text
(config-if)# glbp <group-number> ip [<virtual-ip-address>]
(config-if)# glbp <group-number> priority <priority>
(config-if)# glbp <group-number> preempt
(config-if)# glbp <group-number> timers [msec] <hello-interval> [msec] <hold-interval>
```

### Load Balancing
```text
(config-if)# glbp <group-number> load-balancing {round-robin | weighted | host-dependent}
(config-if)# glbp <group-number> weighting <weight>
```
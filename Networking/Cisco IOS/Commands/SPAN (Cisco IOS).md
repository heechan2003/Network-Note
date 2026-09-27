---
type: command
domain: networking
status: draft
---

# SPAN (Cisco IOS)
Cisco IOS commands for [[Networking/Operations/Switch Port Analyzer (SPAN)|SPAN]].

## Verification
```text
# show monitor session {<session-number> | all}
```

## Local SPAN
```text
(config)# monitor session <session-number> source {interface <interface-id> | vlan <vlan-id>} [rx | tx | both]
(config)# monitor session <session-number> destination interface <interface-id> [encapsulation replicate]
```
`source` selects the interface or VLAN to copy traffic
- optional direction limits it to rx (ingress), tx (egress), or both
`destination` selects the local port that receives the copied traffic
`encapsulation replicate` preserves the original trunk encapsulation on the destination port instead of stripping it

## RSPAN
```text
(config)# vlan <vlan-id>
(config-vlan)# remote-span
```
Creates dedicated VLAN used to carry mirrored traffic between switches

```text
(config)# monitor session <session-number> source {interface <interface-id> | vlan <vlan-id>} [rx | tx | both]
(config)# monitor session <session-number> destination remote vlan <rspan-vlan-id>
```
Source Switch: Copies matched traffic into the RSPAN VLAN

```text
(config)# monitor session <session-number> source remote vlan <rspan-vlan-id>
(config)# monitor session <session-number> destination interface <interface-id>
```
Destination Switch: copies traffic arriving on RSPAN VLAN to a local destination port

## ERSPAN
newly configured ERSPAN session is in `shutdown` state by default
- `no shutdown` in ERSPAN session required
```text
(config)# monitor session <session-number> type erspan-source
(config-mon-erspan-src)# source interface <interface-id> [rx | tx | both]
(config-mon-erspan-src)# destination
(config-mon-erspan-src-dst)# erspan-id <id>
(config-mon-erspan-src-dst)# ip address <destination-ip>
(config-mon-erspan-src-dst)# origin ip address <source-ip>
```
`erspan-id` distinguishes ERSPAN sessions terminating on same destination
`ip address` remote collector reached over IP routing
`origin ip address` sets GRE tunnel source used to reach it

```text
(config)# monitor session <session-number> type erspan-destination
(config-mon-erspan-dst)# destination interface <interface-id>
(config-mon-erspan-dst)# source
(config-mon-erspan-dst-src)# erspan-id <id>
(config-mon-erspan-dst-src)# ip address <destination-ip>
```
Destination configuration: de-encapsulates ERSPAN traffic back onto a local port
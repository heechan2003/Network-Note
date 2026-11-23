---
type: command
domain: networking
status: draft
concepts:
  - "[[Networking/Operations/Switch Port Analyzer (SPAN)|SPAN]]"
---

# SPAN (Cisco IOS)

## Verification
```text
# show monitor session {<session-number> | all}
```

## Local SPAN
```text
(config)# monitor session <session-number> source {interface <interface-id> | vlan <vlan-id>} [rx | tx | both]
(config)# monitor session <session-number> filter vlan <vlan-list>
(config)# monitor session <session-number> destination interface <interface-id> [encapsulation replicate] [ingress {dot1q vlan <vlan-id> | untagged vlan <vlan-id> | vlan <vlan-id>}]
```
`filter vlan`: limits a trunk source to the listed VLANs instead of all VLANs
- port-based sessions only
`encapsulation replicate`: preserves original encapsulation (802.1Q tags)
- Includes Layer 2 frames (BPDUs, CDP, VTP, DTP, PAgP, LACP)
`ingress`: lets the destination port accept incoming traffic (disabled by default) and sets the VLAN it is forwarded in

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
---
type: command
domain: networking
status: draft
aliases:
  - CoPP (Cisco IOS)
sources:
  - https://www.cisco.com/c/en/us/td/docs/routers/ios/config/17-x/qos/b-quality-of-service/m_qos-apply.html
  - https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9300/software/release/17-18/configuration_guide/qos/b_1718_qos_9300_cg/configuring_qos.html
  - https://www.cisco.com/c/en/us/td/docs/routers/ios/config/17-x/qos/b-quality-of-service/m_qos-conavd-oview-0.html
  - https://www.cisco.com/c/en/us/td/docs/routers/ios/config/17-x/qos/b-quality-of-service/m_qos-scheduling.html
concepts:
  - "[[Networking/Operations/Quality of Service (QoS)|QoS]]"
  - "[[Cybersecurity/Defensive Controls/Control Plane Policing (CoPP)|Control Plane Policing]]"
---

# QoS (Cisco IOS)
MQC (Modular QoS CLI): Cisco's class-map / policy-map / service-policy framework used to classify traffic and apply per-class actions

## Verification
```text
# show class-map [<class-map-name>]
# show policy-map [<policy-map-name>]
# show policy-map interface <interface-name>
# show queue <interface-name>
# show mls qos interface <interface-name>
# show ip nbar protocol-discovery interface <interface-name>
```

`show policy-map interface`
- `Priority: Strict`: class is a strict-priority (LLQ) class rather than `bandwidth`-based (CBWFQ)
- `Priority Level: 1/2`: which strict-priority queue the class feeds
- `b/w exceed drops`: drops from the implicit policer capping that class at its configured priority rate
	- prevents starving other queues / not queue-depth drops
- Queue depth/limit/drops are reported once per priority level, not per class

## Classification
```text
(config)# class-map [match-any | match-all] <class-map-name>
(config-cmap)# match access-group {<acl-number> | name <acl-name>}
(config-cmap)# match protocol <protocol-name>
(config-cmap)# match ip dscp <dscp-value>
(config-cmap)# match ip precedence <precedence-value>
(config-cmap)# match cos <cos-value>
(config-cmap)# match input-interface <interface-name>
```
`match-any` matches traffic meeting any one listed criterion
`match-all` (default) requires every criterion to match

### NBAR
```text
(config-if)# ip nbar protocol-discovery
```
Passive Profiles all traffic on interface: provides visibility into what application is ran

## Marking
```text
(config)# policy-map <policy-map-name>
(config-pmap)# class <class-map-name>
(config-pmap)# class class-default
(config-pmap-c)# set dscp <dscp-value>
(config-pmap-c)# set ip precedence <precedence-value>
(config-pmap-c)# set cos <cos-value>
```
`class-default`: system default class matching of unclassified packets

### Table Maps
Table map holds values only
`set` names the from-field to match against and the to-field to write
```text
(config)# table-map <table-map-name>
(config-tablemap)# map from <from-value> to <to-value>
(config-tablemap)# default {<default-value> | copy}
(config-pmap-c)# set <to-field> <from-field> table <table-map-name>
```
- `default <default-value>`: every from-value with no entry -> given one default value
- `default copy`: passes values with no entry through unchanged

### QoS Group
```text
(config-pmap-c)# set qos-group <value>
(config-cmap)# match qos-group <value>
```
Set on ingress, matched by `match qos-group` on egress (same device)

### Trust Boundaries
```text
(config)# mls qos
(config-if)# mls qos trust {cos | dscp | ip-precedence}
(config-if)# mls qos trust device cisco-phone
(config-if)# mls qos cos {<default-cos> | override}
```
`mls qos` enables QoS globally on the switch
`mls qos trust` is configured on the interface facing the trusted endpoint
`mls qos trust device cisco-phone` conditionally trusts a Cisco IP phone detected via CDP while leaving a PC connected through the phone port untrusted
`mls qos cos override` ignores any incoming CoS and always applies the interface's default CoS

## Queuing
Catalyst 9000: Queueing/Scheduling only applied in egress direction
```text
(config-pmap-c)# bandwidth {<kbps> | percent <percent> | remaining percent <percent>}
(config-pmap-c)# queue-limit <number-of-packets>
```
CBWFQ: guarantees the class a minimum share of interface bandwidth during congestion
- `remaining percent`: share of bandwidth left after priority queues and minimum guarantees / sets the excess weight
- `queue-limit` sets how much the class may buffer before the queue is considered full and tail drop applies
- `pak_priority` packets are enqueued even when the queue is full, so the limit is not absolute

### LLQ (Priority Queuing)
```text
(config-pmap-c)# priority [level {1 | 2}] [{<kbps> | percent <percent>} [<burst-bytes>]]
```
Adds strict-priority scheduling to a class within the same `policy-map`
- Traffic in priority class is serviced first ahead of `bandwidth`-based classes
- single `policy-map` can mix one or more `priority` classes with multiple `bandwidth` (CBWFQ) classes
- `level` omitted: single-level priority queue / `level 1` serviced before `level 2`
- `<kbps>` | `percent <percent>`: conditional policer, not a guarantee
	- A priority class may send above its configured rate whenever interface bandwidth is not congested
	- Rate omitted: unpoliced priority class / other classes must use `bandwidth remaining`

## Congestion Avoidance
```text
(config-pmap-c)# random-detect
(config-pmap-c)# random-detect {dscp-based | prec-based}
(config-pmap-c)# random-detect dscp <dscp-value> <min-threshold> <max-threshold> [<mark-probability-denominator>]
(config-pmap-c)# random-detect precedence <precedence-value> <min-threshold> <max-threshold> [<mark-probability-denominator>]
```
- `dscp-based` or `prec-based` selects the field WRED reads when calculating drop probability
- Per-value forms set that marking's own thresholds / lower-priority markings are dropped earlier than higher ones

## Policing
```text
(config-pmap-c)# police <cir> [<bc> [<be>]]
(config-pmap-c-police)# {conform-action | exceed-action | violate-action} <action>
```
Default actions: `conform-action transmit`, `exceed-action drop`

**Two-Rate Policer**
```text
(config-pmap-c)# police cir <cir> [bc <bc>] pir <pir> [be <be>]
```
Adds peak information rate (PIR) above CIR
- giving a third color: conform (<= CIR), exceed (> CIR, <= PIR), violate (> PIR)

## Shaping
Catalyst 9000: Only applied in egress direction
```text
(config-pmap-c)# shape [average | peak] <cir> [<bc> [<be>]]
```
`average`: sends Bc in each Tc
- long-term rate equals configured rate CIR
`peak`: sends Bc plus Be in each Tc
- resulting rate is rate (CIR) multiplied by (1 + Be/Bc) above configured value

### Hierarchical Policy
```text
(config-pmap-c)# service-policy <child-policy-map-name>
```
Nests a child policy-map (queuing/LLQ) inside a parent class (usually a `shape` class-default)
- Child policy is configured and evaluated first, then referenced inside the parent class via `service-policy`

## Policy Application
```text
(config-if)# service-policy {input | output} <policy-map-name>
```

## Control Plane Policing
Policy applies to traffic destined to the device's own CPU
```text
# show policy-map control-plane [input class <class-map-name>]
(config)# control-plane
(config-cp)# service-policy input <policy-map-name>
```
- `police` conform/exceed/violate actions are typically `transmit` or `drop`
- `class-default` catches unmatched traffic including Layer 2 protocols (CDP, STP) that IP ACLs cannot classify

---
type: command
domain: networking
status: draft
sources:
  - https://www.cisco.com/c/en/us/td/docs/routers/ios/config/17-x/qos/b-quality-of-service/m_qos-apply.html
  - https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9300/software/release/17-18/configuration_guide/qos/b_1718_qos_9300_cg/configuring_qos.html
---

# QoS (Cisco IOS)
## Verification
```text
# show class-map [<class-map-name>]
# show policy-map [<policy-map-name>]
# show policy-map interface <interface-name>
# show queue <interface-name>
# show mls qos interface <interface-name>
# show ip nbar protocol-discovery interface <interface-name>
```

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
`match-all` (the default) requires every criterion to match

### NBAR
```text
(config-if)# ip nbar protocol-discovery
```
Passive Profiles all traffic on interface: provides visibility into what application is ran

## Marking
```text
(config)# policy-map <policy-map-name>
(config-pmap)# class <class-map-name>
(config-pmap-c)# set dscp <dscp-value>
(config-pmap-c)# set ip precedence <precedence-value>
(config-pmap-c)# set cos <cos-value>
```

## Trust Boundaries
```text
(config)# mls qos
(config-if)# mls qos trust {cos | dscp | ip-precedence}
(config-if)# mls qos trust device cisco-phone
(config-if)# mls qos cos {<default-cos> | override}
```
`mls qos` enables QoS globally on the switch
`mls qos trust` is configured on the interface facing the trusted endpoint
`mls qos trust device cisco-phone` conditionally trusts a Cisco IP phone detected via CDP while leaving a PC connected through the phone untrusted
`mls qos cos override` ignores any incoming CoS and always applies the interface's default CoS

## Queuing
```text
(config-pmap-c)# bandwidth {<kbps> | percent <percent> | remaining percent <percent>}
(config-pmap-c)# queue-limit <number-of-packets>
```
CBWFQ: guarantees the class a share of interface bandwidth during congestion
`queue-limit` sets the class's queue depth before tail drop applies

### LLQ (Priority Queuing)
```text
(config-pmap-c)# priority {<kbps> | percent <percent>} [<burst-bytes>]
```
Adds strict-priority scheduling to a class within the same `policy-map`
- Traffic in priority class is serviced first ahead of `bandwidth`-based classes
- single `policy-map` can mix one or more `priority` classes with multiple `bandwidth` (CBWFQ) classes

## Policing
```text
(config-pmap-c)# police <cir> [<bc> [<be>]] [conform-action <action> [exceed-action <action> [violate-action <action>]]]
```
Default actions: `conform-action transmit`, `exceed-action drop`. Never buffers — conforming traffic is sent, non-conforming traffic is dropped or remarked immediately.

**Two-Rate Policer**
```text
(config-pmap-c)# police cir <cir> [bc <bc>] pir <pir> [be <be>] [conform-action <action> exceed-action <action> violate-action <action>]
```
Adds a peak information rate (PIR) above CIR, giving a third color: conform (<= CIR), exceed (> CIR, <= PIR), violate (> PIR)

## Shaping
```text
(config-pmap-c)# shape average <cir> [<bc> [<be>]]
```

## Policy Application
```text
(config-if)# service-policy {input | output} <policy-map-name>
```
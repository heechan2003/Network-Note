---
type: command
domain: networking
status: draft
sources:
  - https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/fnetflow/configuration/xe-16-12/fnf-xe-16-12-book.html
---

# NetFlow (Cisco IOS)
Cisco IOS commands for [[Networking/Operations/NetFlow|NetFlow]].
Flexible NetFlow (FNF) config is built from three independent components then applied to an interface

## Verification
```text
# show flow record [<record-name>]
# show flow exporter [<exporter-name>]
# show flow monitor [<monitor-name>]
# show flow monitor <monitor-name> cache
# show flow interface <interface-name>
```
`show flow monitor <monitor-name> cache`: displays the live flow entries currently held by that monitor
`show flow interface`: confirms which flow monitor and direction are applied to an interface

## Flow Record
Flow Monitor must not be in use to apply Flow Records
- `no ip flow monitor` to remove monitor from interfaces
```text
(config)# flow record <record-name>
(config-flow-record)# match {ipv4 | ipv6} {source | destination} address
(config-flow-record)# match transport {source-port | destination-port}
(config-flow-record)# match {ipv4 | ipv6} protocol
(config-flow-record)# collect counter {bytes | packets}
(config-flow-record)# collect timestamp sys-uptime {first | last}
```
`match` fields define the flow key: traffic differing in any `match` field becomes a separate flow entry in the cache
`collect` fields are non-key metadata gathered per flow but not used to distinguish flows

## Flow Exporter
```text
(config)# flow exporter <exporter-name>
(config-flow-exporter)# destination <collector-address>
(config-flow-exporter)# source <interface-name>
(config-flow-exporter)# transport udp <port-number>
(config-flow-exporter)# export-protocol netflow-v9
```

## Flow Monitor
```text
(config)# flow monitor <monitor-name>
(config-flow-monitor)# record <record-name>
(config-flow-monitor)# exporter <exporter-name>
(config-flow-monitor)# cache timeout active <seconds>
(config-flow-monitor)# cache timeout inactive <seconds>
```
- `cache timeout active`: forces export of a still-active long-lived flow at this interval so it isn't held indefinitely
- `cache timeout inactive`: exports and removes a flow once it has seen no new traffic for this interval

## Interface Assignment
```text
(config-if)# ip flow monitor <monitor-name> {input | output}
```
Applies the flow monitor to the interface and direction where flows should be measured

---
type: command
domain: networking
status: draft
sources:
  - https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/fnetflow/configuration/xe-16-12/fnf-xe-16-12-book.html
  - https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/fnetflow/configuration/xe-16-12/fnf-xe-16-12-book/fnf-fnetflow.html
concepts:
  - "[[Networking/Operations/NetFlow|NetFlow]]"
---

# NetFlow (Cisco IOS)
Flexible NetFlow (FNF) config is built from three required components and an optional sampler, then applied to an interface

## Verification
```text
# show flow record [<record-name>]
# show flow exporter [<exporter-name>]
# show flow monitor [<monitor-name>]
# show flow monitor <monitor-name> cache
# show flow interface <interface-name>
# show sampler [<sampler-name>]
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
- `destination`: the only mandatory exporter setting
	- create one exporter each for one recorder and reference all of them in the monitor
- `source`: optional / defaults to the address of the outgoing interface toward the collector
- `transport udp`: optional / defaults to UDP 9995
- `export-protocol`: optional / defaults to `netflow-v9`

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

### Predefined Records
```text
(config-flow-monitor)# record netflow ipv4 original-input
```
Emulates classic (ingress) NetFlow
- Referenced directly from the monitor

## Flow Sampler
Optional: takes effect only when attached to a monitor on an interface
```text
(config)# sampler <sampler-name>
(config-sampler)# mode {deterministic | random} 1 out-of <window-size>
```
- `deterministic`: samples every Nth packet
- `random`: samples one randomly chosen packet in each window of N

## Interface Assignment
```text
(config-if)# ip flow monitor <monitor-name> [sampler <sampler-name>] {input | output}
(config-if)# ipv6 flow monitor <monitor-name> [sampler <sampler-name>] {input | output}
```
Applies the flow monitor to the interface and direction where flows should be measured
- `sampler`: monitors only the sampled packets instead of all traffic
- To track a single subinterface apply the monitor under that subinterface `(config-subif)#` rather than the physical interface

---
type: command
domain: networking
status: draft
---

# IP SLA (Cisco IOS)
Cisco IOS commands for [[Networking/Operations/IP SLA|IP SLA]].

## Verification
```text
# show ip sla configuration [<operation-number>]
# show ip sla statistics [<operation-number>]
```

## Operation
```text
(config)# ip sla <operation-number>
(config-ip-sla)# icmp-echo <destination-address> [source-interface <interface-name>]
(config-ip-sla)# udp-jitter <destination-address> <destination-port>
(config-ip-sla)# tcp-connect <destination-address> <destination-port>
(config-ip-sla)# http get <url>
```
Each operation number is a separate probe with its own type, target, and settings
- `icmp-echo`: reachability and round-trip time
- `udp-jitter`: jitter, latency, and packet loss (voice/video-relevant metrics)
- `tcp-connect`: reachability of a specific TCP service
- `http`: HTTP GET response time to a web server

### Operation Settings
Entered in the operation type's own submode
- equally available under `udp-jitter` ,`tcp-connect`, `http`
```text
(config-ip-sla-echo)# frequency <seconds>
(config-ip-sla-echo)# timeout <milliseconds>
(config-ip-sla-echo)# threshold <milliseconds>
(config-ip-sla-echo)# tag <text>
```
 `frequency`: how often the operation repeats
 `timeout`: how long to wait for a response before declaring the probe failed
 `threshold`: elevated response time shown in `show ip sla statistics` / usable to trigger reaction events
 `tag`: label identifying the operation in output / useful for several operations
 
## Responder
```text
(config)# ip sla responder
```
Configured on the target device
- Required for udp-jitter to get precise one-way and round-trip timing
- Target must be a Cisco device

## Scheduling
```text
(config)# ip sla schedule <operation-number> life {forever | <seconds>} start-time now
```
Operation must be scheduled to run


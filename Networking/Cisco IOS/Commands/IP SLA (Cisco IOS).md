---
type: command
domain: networking
status: draft
---

# IP SLA (Cisco IOS)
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
(config-ip-sla)# frequency <seconds>
```
Each operation number is a separate probe with its own type, target, and frequency
- `icmp-echo`: reachability and round-trip time
- `udp-jitter`: jitter, latency, and packet loss (voice/video-relevant metrics)
- `tcp-connect`: reachability of a specific TCP service

## Responder
```text
(config)# ip sla responder
```
Configured on the target device
- Required for udp-jitter to get precise one-way and round-trip timing / not required for icmp-echo

## Scheduling
```text
(config)# ip sla schedule <operation-number> life {forever | <seconds>} start-time now
```
Operation must be scheduled to run


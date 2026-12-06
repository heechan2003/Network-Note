---
type: concept
domain: networking
status: draft
commands:
  - "[[Networking/Cisco IOS/Commands/IP SLA (Cisco IOS)|IP SLA (Cisco IOS)]]"
---

# IP SLA
IP Service Level Agreement: source device generates synthetic probe traffic to a target and measures reachability, latency, jitter, and packet loss
- Active Monitoring
- End-to-end view of the path traffic actually takes (provider SLA covers only the provider's network so IP SLA also verifies provider compliance)
![[IP SLA-img-20260922-010521.png]]

## Source and Responder
| Role      | Function                                                                                       |
| --------- | ---------------------------------------------------------------------------------------------- |
| Source    | sends probes and records results                                                               |
| Responder | Cisco device at the target that timestamps probe packets on arrival and departure for accuracy |
jitter-sensitive operations need a Cisco responder for accurate one-way and round-trip timing
- One-way delay also needs source and responder clocks synchronized (e.g. NTP) / one-way values read 0 without it

## Operation
IP SLA Measurement

| Type         | Measures                                              |
| ------------ | ------------------------------------------------------ |
| icmp-echo    | Reachability, round-trip time                          |
| udp-jitter   | Jitter, latency, packet loss (voice/video-relevant)     |
| tcp-connect  | Reachability of a specific TCP service                 |
| http         | Web server response time                                |

## IP SLA Track Objects
IP SLA results are commonly bound to a track object
- HSRP: shifts priority down when the tracked operation fails, triggering failover to the standby router
- Static routing: removes a tracked static route from the routing table when the operation fails, allowing a floating backup route to take over
- PBR: conditionally forwards traffic based on tracked reachability of a next hop

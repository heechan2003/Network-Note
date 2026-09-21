---
type: command
domain: networking
status: reviewed
aliases:
  - traceroute - tracert
  - tracert
---

# traceroute
`traceroute` (Unix-like systems) and `tracert` (Windows) elicit responses from successive hop limits to estimate a path
- asterisk means no matching reply arrived before the timeout. Later hops may still respond

## Operation
Uses TTL field in IP packet header / decreased by 1 per router forward
- Each IP packet is Probe: ICMP / UDP / TCP depending on Operating System
![[traceroute-img-20260921-170004.png]]
![[traceroute-img-20260921-170453.png]]
1. H1 sends trace to S1: First IP Packet to R1 with TTL of 1
	- R1 wants to forward to R2 but TTL is 0: TTL exceed sent to H1
2. H1 sends trace to S1
	1. Second IP Packet with TTL of 2: R2 TTL exceed sent to R1 > H1
	2. Third IP packet with TTL of 3: R3 TTL exceed sent to R2 > R1 > H1
3. H1 sends and trace with TTL of 4 and reaches S1: S1 replies with ICMP Reply

## Syntax:
```text
tracert [options] destination
traceroute [options] destination
```

```text
Windows tracert:
-d: do not resolve addresses to hostnames
-h <max_hops>: maximum number of hops
-w <timeout_ms>: timeout for each reply in milliseconds

Typical Unix traceroute:
-n: do not resolve addresses to hostnames
-m <max_hops>: maximum number of hops
-w <seconds>: wait time for a probe reply
```
Unix options vary by implementation
 
## Cisco IOS
```text
# traceroute <destination> [source <source-address-or-interface>] [probe <count>] [timeout <seconds>] [ttl <minimum> <maximum>]
```
IOS `traceroute` sends UDP probes with increasing TTL by default, similar to Unix-like `traceroute`
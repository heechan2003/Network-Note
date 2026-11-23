---
type: command
domain: networking
status: reviewed
aliases:
  - traceroute - tracert
  - tracert
sources:
  - https://www.cisco.com/c/en/us/support/docs/ip/routing-information-protocol-rip/13730-ext-ping-trace.html
---

# traceroute
`traceroute` (Unix-like systems) and `tracert` (Windows) elicit responses from successive hop limits to estimate a path
- asterisk means no matching reply arrived before the timeout. Later hops may still respond

## Operation
Uses TTL field in IP packet header / decreased by 1 per router forward
- Each IP packet is Probe: [[Networking/Layer 3/Internet Control Message Protocol (ICMP)|ICMP]] / UDP / TCP depending on Operating System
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

### Extended Traceroute
Typing `# traceroute` with no destination starts an interactive dialog
- Only available in privileged EXEC mode

Prompts for:
- Protocol
- Target address
- Source address
- Timeout
- Probe count
- Minimum/maximum TTL
- Destination port (default 33434)
- IP options such as loose/strict source route

### Response Codes
IOS prints the ICMP Destination Unreachable code it received
- Symbol tells you who gave up and how far the packet got

| Symbol | ICMP Type/Code | Sender                 | Meaning                                                                                        |
| ------ | -------------- | ---------------------- | ---------------------------------------------------------------------------------------------- |
| `!N`   | 3/0            | Router on the path     | Router has no route to the destination network                                                 |
| `!H`   | 3/1            | Last-hop router        | Destination subnet reached but host did not answer / from failed ARP/ND or a host that is down |
| `!A`   | 3/13           | Any router or firewall | An ACL or other policy refused the packet                                                      |
| `!P`   | 3/2            | Destination host       | Packet arrived and host refused the transport protocol                                         |
| `*`    | -              | -                      | No reply arrived before timeout                                                                |


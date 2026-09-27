---
type: command
domain: networking
status: reviewed
---

# ping
test network connectivity and measure response time with [[Networking/Layer 3/Internet Control Message Protocol (ICMP)|ICMP]] Echo Request and Echo Reply messages

## Syntax:
```text
ping \<hostname or IP address\>
```
 
```text
Windows:
/t: send requests until stopped
/n <count>: number of Echo Requests
/l <size>: payload size in bytes
/a: attempt reverse name resolution

Typical Unix-like systems:
-c <count>: number of Echo Requests
-s <size>: payload size in bytes
```
 
## Cisco IOS
```text
# ping <destination> [source <source-address-or-interface>] [repeat <count>] [size <bytes>] [timeout <seconds>]
```

### Extended Ping
Typing `# ping` with no destination starts an interactive dialog prompting for protocol, target, repeat count, size, timeout, and extended options such as source address
- Extended ping is only available in privileged EXEC mode
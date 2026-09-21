---
type: command
domain: networking
status: reviewed
---

# ping
test network connectivity and measure response time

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
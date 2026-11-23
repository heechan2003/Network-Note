---
type: command
domain: networking
status: reviewed
sources:
  - https://www.cisco.com/c/en/us/support/docs/ios-nx-os-software/ios-software-releases-121-mainline/12778-ping-traceroute.html
  - https://www.cisco.com/c/en/us/support/docs/ip/routing-information-protocol-rip/13730-ext-ping-trace.html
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
# ping <destination> [source <source-address-or-interface>] [repeat <count>] [size <bytes>] [timeout <seconds>] [df-bit]
```
- `source`: set the source address; from a loopback, also tests the destination's route back to it. Requires the full interface name, such as `Loopback101`
- `size`: datagram size including IP and ICMP headers, so `size 1500` fills a 1500-byte MTU; Windows `/l` and Unix `-s` count only the payload
- `df-bit`: set Don't Fragment flag

### Output

```console
R1# ping 10.1.12.2
Type escape sequence to abort.
Sending 5, 100-byte ICMP Echos to 10.1.12.2, timeout is 2 seconds:
.!!!!
Success rate is 80 percent (4/5), round-trip min/avg/max = 1/1/1 ms
```
Defaults: 5 Echo Requests, 100 bytes, 2-second timeout


| Character | Meaning                              |
| --------- | ------------------------------------ |
| `!`       | Echo Reply received                  |
| `.`       | Timed out waiting for a reply        |
| `U`       | Destination Unreachable received     |
| `Q`       | Source quench (destination too busy) |
| `M`       | Could not fragment                   |
| `?`       | Unknown packet type                  |
| `&`       | Packet lifetime (TTL) exceeded       |

### Extended Ping
Typing `# ping` with no destination starts an interactive dialog prompting for protocol, target, repeat count, size, timeout, and extended options such as source address
- Extended ping is only available in privileged EXEC mode

**Sweep range of sizes**
prompts for minimum size, maximum size, and interval, then sends Echo Requests at each size in that range
- with the DF bit set, the largest size still answered with `!` (before `M` appears) is the smallest MTU along the path
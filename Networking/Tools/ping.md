---
type: command
domain: networking
status: reviewed
---

# ping

ping - test network connectivity and measure response time
 
## Syntax:

```text
ping \<hostname or IP address\>
```
 
## Common Options

Options are platform specific.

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
 
## Notes:

- `ping` normally sends ICMP Echo Requests and reports Echo Replies
- A timeout is ambiguous: the destination or an intermediate path might be
  unavailable, ICMP might be filtered or rate-limited, or the response might
  simply arrive too late

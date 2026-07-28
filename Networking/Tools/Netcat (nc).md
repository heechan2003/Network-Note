---
type: command
domain: networking
status: imported
aliases:
  - nc
---

# Netcat (nc)

`nc` (Netcat) reads and writes data across TCP or UDP network connections.
Options vary among OpenBSD, GNU, traditional, and vendor implementations, so
check the local `nc` manual.
 
## Syntax:

```text
nc [options] host port
```
 
## Options:

```text
-v: verbose mode  
-l: listen mode for inbound connections  
-p PORT: select a local source port (meaning varies by implementation)
-u: UDP instead of TCP  
-n: Skip DNS resolution (use numeric IPs)  
-z: Zero-I/O mode (used for scanning ports)
```
 
## Examples:

```text
nc example.com 80
```

```text
nc -l 2220
```

```text
nc -n 192.168.1.10 22
```
 
## Notes:

- Netcat can act as a client or server, making it extremely versatile
- Useful for authorized service testing and simple data transfers
- `-z` performs zero-I/O connection probing; use it only on systems you are
  authorized to test

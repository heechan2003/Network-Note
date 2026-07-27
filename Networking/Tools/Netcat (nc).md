---
type: command
domain: networking
status: imported
aliases:
  - nc
---

# Netcat (nc)

nc - Netcat, read/write data across newtork connections (TCP/UDP)
 
## Syntax:

```text
nc [options] host port
```
 
## Options:

```text
-v: verbose mode  
-l: listen mode for inbound connections  
-p PORT  
-u: UDP instead of TCP  
-n: Skip DNS resolution (use numeric IPs)  
-z: Zero-I/O mode (used for scanning ports)
```
 
## Examples:

```text
nc example.com 80
```

```text
nc -l -p 2220
```

```text
nc -n 192.168.1.10 22
```
 
## Notes:

- Netcat can act as a client or server, making it extremely versatile
- Useful for testing, port scanning, simple file transfers
- -z is useful for port scanning, does not send data

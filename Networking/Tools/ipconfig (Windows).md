---
type: command
domain: networking
status: imported
aliases:
  - ipconfig
---

# ipconfig (Windows)

ipconfig - display current TCP/IP network configuration, contorl the DHCP client
 
## Syntax:

```text
ipconfig
```
 
## Options:

```text
/all: display current basic TCP/IP configuration for all network adapters  
/release: releases the current IP address back to DHCP server  
/renew: forces pc to request a new IP address from DHCP server'  
/displaydns: display dns caches  
/flushdns: clears the DNS resolver cache
```
 
## Notes:

- 169.254.1.0 - 169.254.254.255 (APIPA address) means computer failed to reach the DHCP server

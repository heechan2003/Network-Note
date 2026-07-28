---
type: command
domain: networking
status: reviewed
aliases:
  - ipconfig
---

# ipconfig (Windows)

`ipconfig` displays Windows TCP/IP configuration and controls selected DNS and
DHCP client operations.
 
## Syntax:

```text
ipconfig
```
 
## Options:

```text
/all: display current basic TCP/IP configuration for all network adapters  
/release: releases the current IP address back to DHCP server  
/renew: requests renewal of the current DHCP lease; the server can renew the same address
/displaydns: display dns caches  
/flushdns: clears the DNS resolver cache
```
 
## Notes:

- A Windows host can self-assign an IPv4 link-local (APIPA) address in the
  usable `169.254.1.0` through `169.254.254.255` range when no DHCP lease is
  available. This indicates link-local autoconfiguration, not proof of one
  specific DHCP-server fault.

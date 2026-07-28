---
type: command
domain: networking
status: imported
---

# arp Command Examples

The legacy `arp` command displays or changes IPv4 neighbor-cache entries. Syntax
and required privileges vary by operating system; modern Linux generally uses
`ip neigh`.
 
## Syntax:

```text
arp [option]
```
 
## Options:

```text
-a: display the current ARP cache table  
-d [IP]: delete the ARP cache entry for IP  
-s [IP] [MAC]: add a static ARP entry
```
 
## Examples:

```text
arp -d 192.168.1.100
```

```text
arp -s 192.168.1.50 00-aa-00-4f-2a-9c
```

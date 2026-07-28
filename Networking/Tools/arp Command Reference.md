---
type: command
domain: networking
status: imported
---

# arp Command Reference

```text
arp - display and modify IPv4-to-link-layer neighbor-cache entries
```
 
## Syntax:

```text
arp [options] [inet_addr]
```
 
## Options:

```text
-a: displays the current ARP entries  
-s: add a static entry to ARP table  
-d: deletes the specified entry from the ARP table
```
 
## Notes:

- Dynamic entries are learned and aged by the system; static entries are
  manually configured and normally do not age in the same way
- A static entry can pin a known IPv4/MAC mapping for a small, explicitly
  managed set of peers, but it does not generally secure a LAN against ARP
  spoofing and creates operational overhead
- Command syntax and privileges vary by operating system; modern Linux normally
  uses `ip neigh`

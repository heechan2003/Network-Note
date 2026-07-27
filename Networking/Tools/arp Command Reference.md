---
type: command
domain: networking
status: imported
---

# arp Command Reference

```text
arp - display and modify the IP-to-MAC address translation tables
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

- Type/dynamic: learned via ARP, Type/static: default entry
- Static ARP entries are used for security purposes (mitigate ARP poisoning attacks)

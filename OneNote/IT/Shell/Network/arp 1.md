```
arp - display and modify the IP-to-MAC address translation tables
```
 
### Syntax:

```
arp [options] [inet_addr]
```
 
### Options:

```
-a: displays the current ARP entries  
-s: add a static entry to ARP table  
-d: deletes the specified entry from the ARP table
```
 
### Notes:

- Type/dynamic: learned via ARP, Type/static: default entry
- Static ARP entries are used for security purposes (mitigate ARP poisoning attacks)
arp - manage address resolution protocol cache on a system
 
### Syntax:

```
arp [option]
```
 
### Options:

```
-a: display the current ARP cache table  
-d [IP]: delete the ARP cache entry for IP  
-s [IP] [MAC]: add a static ARP entry
```
 
### Examples:

```
arp -d 192.168.1.100
```

```
arp -s 192.168.1.50 00-aa-00-4f-2a-9c
```
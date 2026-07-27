---
type: command
domain: networking
status: imported
---

# DAI (Cisco IOS)

```text
sh ip arp inspection  
sh ip arp inspection interfaces
```
 
// Global Configuration Mode  
ip arp inspection vlan vlan-num: enable arp inspection
 
```text
ip arp inspection validate [options]
```

```text
Must configure them together for multiple checks (ie. validate dst-mac ip src-mac)
```

- ```text
    dst-mac: validation of dest MAC-addr in header and actual target MAC addr
    ```
    
    ```text
    Drops packet if invalid
    ```
    

```text
ip: validation of ARP body for invalid and unexpected IP address / checks all ARP requests and reponses
```

- ```text
    src-mac: validation of source MAC-addr in header and actual source MAC addr
    ```
    
    ```text
    Drops packet if invalid
    ```
    
 
// Interface configuration Mode  
ip arp inspection trust: configure port as trusted
 
```text
ip arp inspection limit rate number [burst interval second]
```

```text
limit crossed: interface is err-disabled
```

```text
Default: Rate of 15 packets per second
```

```text
rate: amount of packet allowed in one second
```

```text
burst interval: configured seconds for rate
```

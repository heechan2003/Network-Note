```
sh ip arp inspection  
sh ip arp inspection interfaces
```
 
// Global Configuration Mode  
ip arp inspection vlan vlan-num: enable arp inspection
 
```
ip arp inspection validate [options]
```

```
Must configure them together for multiple checks (ie. validate dst-mac ip src-mac)
```

- ```
    dst-mac: validation of dest MAC-addr in header and actual target MAC addr
    ```
    
    ```
    Drops packet if invalid
    ```
    

```
ip: validation of ARP body for invalid and unexpected IP address / checks all ARP requests and reponses
```

- ```
    src-mac: validation of source MAC-addr in header and actual source MAC addr
    ```
    
    ```
    Drops packet if invalid
    ```
    
 
// Interface configuration Mode  
ip arp inspection trust: configure port as trusted
 
```
ip arp inspection limit rate number [burst interval second]
```

```
limit crossed: interface is err-disabled
```

```
Default: Rate of 15 packets per second
```

```
rate: amount of packet allowed in one second
```

```
burst interval: configured seconds for rate
```
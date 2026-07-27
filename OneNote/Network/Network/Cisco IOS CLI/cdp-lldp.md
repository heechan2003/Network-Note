```
sh cdp: cdp information of device  
sh cdp traffic: cdp packets / messages  
sh cdp interface  
sh cdp neighbors [option]
```

```
detail: displays IP addresses as well
```
 
```
sh lldp  
sh lldp traffic  
sh lldp interface  
sh lldp neighbors
```
 
// Global Configuration Mode  
cdp run: enable cdp globally / ran by default  
cdp timer seconds: Configure CDP timer  
cdp holdtime seconds: Configure CDP holdtime
 
```
lldp run: enable lldp globally / disabled by default  
lldp timer seconds  
lldp holdtime seconds: How long a receiving neighbor should keep the information before discarding it  
lldp reinit seconds: specify delay time in seconds for LLDP to initialize
```
 
```
lldp tlv-select management-address: Prevent the switch's IP address from being visible in LLDP without disabling
```
 
// Interface Configuraiton Mode  
cdp enable: enable cdp by interface
 
```
lldp transmit: enable lldp on specific interface (tx)  
lldp receive: enable lldp on specific interface (rx)
```

```
Enable both to send and receive lldp messages, lldp must be enabled globally too
```
---
type: command
domain: networking
status: reviewed
---

# CDP and LLDP (Cisco IOS)

```text
sh cdp: cdp information of device  
sh cdp traffic: cdp packets / messages  
sh cdp interface  
sh cdp neighbors [option]
```

```text
detail: displays IP addresses as well
```
 
```text
sh lldp  
sh lldp traffic  
sh lldp interface  
sh lldp neighbors
```
 
// Global Configuration Mode  
cdp run: enable cdp globally / ran by default  
cdp timer seconds: Configure CDP timer  
cdp holdtime seconds: Configure CDP holdtime
 
```text
lldp run: enable lldp globally / disabled by default  
lldp timer seconds  
lldp holdtime seconds: How long a receiving neighbor should keep the information before discarding it  
lldp reinit seconds: specify delay time in seconds for LLDP to initialize
```
 
```text
no lldp tlv-select management-address: suppress the management-address TLV
```

The positive `lldp tlv-select management-address` command enables that TLV;
the `no` form suppresses it on platforms supporting this syntax.
 
// Interface Configuration Mode
cdp enable: enable cdp by interface
 
```text
lldp transmit: enable lldp on specific interface (tx)  
lldp receive: enable lldp on specific interface (rx)
```

```text
Enable both to send and receive lldp messages, lldp must be enabled globally too
```

---
type: command
domain: networking
status: reviewed
---

# Configuration (Cisco IOS)

```text
conf t: enter global configuration terminal
```
 
```text
sh running-config: current, active configuration  
sh startup-config: Configuration file that will be loaded on restart of the device
```
 
```text
write memory: legacy command to save the running configuration
copy running-config startup-config
```

Prefer the explicit `copy running-config startup-config` form in procedures.

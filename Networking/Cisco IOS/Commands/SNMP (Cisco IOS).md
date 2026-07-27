---
type: command
domain: networking
status: imported
---

# SNMP (Cisco IOS)

// Global Configuration Mode  
snmp-server community community-str [option]: Configure SNMP community strings

```text
ro: read only, no Set Messages
```

```text
rw: read/write, can use Set Messages
```
 
```text
snmp-server host ip-addr version {2c | 3} community-str: Specify the NMS, version, and the community
```
 
```text
snmp-server enable traps [option]: configure trap types to send to the NMS
```

```text
snmp linkdown linkup
```

```text
config
```

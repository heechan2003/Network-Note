// Global Configuration Mode  
snmp-server community community-str [option]: Configure SNMP community strings

```
ro: read only, no Set Messages
```

```
rw: read/write, can use Set Messages
```
 
```
snmp-server host ip-addr version {2c | 3} community-str: Specify the NMS, version, and the community
```
 
```
snmp-server enable traps [option]: configure trap types to send to the NMS
```

```
snmp linkdown linkup
```

```
config
```
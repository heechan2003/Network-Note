---
type: command
domain: networking
status: imported
---

# Logging (Cisco IOS)

// Global Configuration Mode  
logging console {level | keyword}: logging to console line  
logging monitor {level | keyword}: logging to vty lines  
loggiing buffered [size] {level | keyword}: buffer size in bytes

```text
level/debugging: logging on all levels 
```

```text
logging [host] server-ip: configure logging to external server  
logging trap  {level | keyword}: Sets logging level for the external server
```
 
```text
service timestamps log [options]: enable timestamp
```

```text
downtime
```

```text
uptime
```

```text
service sequence-numbers: enable sequence numbers
```
 
```text
// Line Configuration Mode  
logging synchronous: synchronize syslogs to commands
```

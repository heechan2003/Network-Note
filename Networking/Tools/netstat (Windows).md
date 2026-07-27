---
type: command
domain: networking
status: imported
aliases:
  - netstat
---

# netstat (Windows)

netstat - displays information about active network connections
 
## Syntax:

```text
netstat [options]
```
 
## Options:

```text
-a: display all connections and listening ports  
-n: display addresses and ports in numerical form  
-r: routing table  
-o display the process ID (PID) associated with each connection
```
 
## Examples:

```text
netstat -ano
```

```text
netsat -an 5: update output every 5 seconds
```

```text
netstat -an | Select-String "LISTENING": show program listening for connections
```

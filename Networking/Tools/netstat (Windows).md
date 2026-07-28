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
-o: display the process ID (PID) associated with each connection
```
 
## Examples:

```text
netstat -ano
```

```text
netstat -an 5
```

Updates the output every 5 seconds.

```powershell
netstat -an | Select-String "LISTENING"
```

The PowerShell pipeline filters for listening sockets; it does not identify the
program unless PID information such as `-o` is also requested and correlated.

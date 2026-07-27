netstat - displays information about active network connections
 
### Syntax:

```
netstat [options]
```
 
### Options:

```
-a: display all connections and listening ports  
-n: display addresses and ports in numerical form  
-r: routing table  
-o display the process ID (PID) associated with each connection
```
 
### Examples:

```
netstat -ano
```

```
netsat -an 5: update output every 5 seconds
```

```
netstat -an | Select-String "LISTENING": show program listening for connections
```
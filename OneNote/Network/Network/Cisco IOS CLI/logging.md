// Global Configuration Mode  
logging console {level | keyword}: logging to console line  
logging monitor {level | keyword}: logging to vty lines  
loggiing buffered [size] {level | keyword}: buffer size in bytes

```
level/debugging: logging on all levels 
```

```
logging [host] server-ip: configure logging to external server  
logging trap  {level | keyword}: Sets logging level for the external server
```
 
```
service timestamps log [options]: enable timestamp
```

```
downtime
```

```
uptime
```

```
service sequence-numbers: enable sequence numbers
```
 
```
// Line Configuration Mode  
logging synchronous: synchronize syslogs to commands
```
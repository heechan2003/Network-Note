traceroute - maps the path that packets take from source to host
 
### Syntax:

```
traceroute [options] [destination]
```
 
### Options:

```
-d: no resolved addresses to hostnames  
-h [max_hops]: specifies the maximum number of hops  
-w [timeout_ms]: timeout for each reply in milliseconds
```
 
### Examples:

```
tracert -d google.com
```

```
tracert -h 15 8.8.8.8
```
 
### Notes:

- Failure on Hop 3 means it happend between Hop 2 and Hop 3
- Routers often block ICMP packets (tracert), *** means router is dropping or blocking
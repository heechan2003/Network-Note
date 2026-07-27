---
type: command
domain: networking
status: imported
---

# nslookup

nslookup - query internet name servers interactively
 
## Syntax:

```text
nslookup [option] [host]
```
 
## Options:

```text
-type=[record]: search for a specific record type (A, MX, NS...)  
[server]: query a specific DNS server instead of default
```
 
## Examples:

```text
nslookup: enter interactive mode  
nslookup google.com  
nslookup -type=mx gmail.com  
nslookup apple.com 8.8.8.8
```
 
## Notes:

Map Domain names to IP addresses  
Test DNS server activity

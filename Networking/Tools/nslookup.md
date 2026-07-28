---
type: command
domain: networking
status: reviewed
---

# nslookup

`nslookup` queries DNS servers interactively or non-interactively. Option
spelling differs among implementations.
 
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

Query DNS record types and compare answers from specific resolvers. A response
or timeout alone does not prove the health of the entire DNS resolution path.

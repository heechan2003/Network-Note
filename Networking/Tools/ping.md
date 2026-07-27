---
type: command
domain: networking
status: imported
---

# ping

ping - test network connectivity and measure response time
 
## Syntax:

```text
ping \<hostname or IP address\>
```
 
## Options:

```text
/t: send request until stopped  
/n \<count\> | -c \<count\>: specifies total number of requests to send  
/l \<size\> | -s \<size\>: specifies the size of the data packets in bytes  
/a: specifies reverse name resolution to display the hostname for the target IP address 
```
 
## Notes:

- ping uses the ICMP to send an echo request and wait for an echo reply
- Request timed out: device offline or firewall blocking ICMP traffic

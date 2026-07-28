---
type: command
domain: networking
status: imported
---

# DNS (Cisco IOS)

```text
sh hosts: shows cached name/IP address mappings
```
 
// Global Configuration Mode  
ip dns server: configure router as DNS server  
ip host hostname ip-address: configure hostname/IP mappings
 
```text
ip name-server <server-address>: configure a recursive DNS server for device
lookups
```
 
```text
ip domain name domain-name: Configure device's domain name
```

```text
On classic IOS workflows, the hostname and domain name form the default RSA key
name and are commonly configured before `crypto key generate rsa`. Exact
requirements vary when a key label or newer key-management syntax is used.
```
 
```text
ip domain-lookup: enable router to perform DNS queries
```

```text
enabled by default
```

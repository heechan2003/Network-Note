---
type: command
domain: networking
status: imported
aliases:
  - nmap
---

# Nmap

nmap - Discover hosts, open ports, services, OS info, vulnerabilities (with scripts)
 
## Syntax:

```text
nmap [options] target
```
 
## Options:

```text
-p PORTS  
-F: Fast scan (top 100 ports)  
-p-: ports 1 through 65535
```
 
```text
# scan types  
-sS: TCP SYN (half-open) scan
-sT: TCP connect scan  
-sU: UDP scan  
-sV: Service and version detection  
-O: OS detection  
-A: Aggressive scan (OS + version + scripts + traceroute)
```
 
## Examples:

```text
nmap example.com
```

```text
nmap -p 22,80,443 192.168.1.5
```

```text
nmap -sV example.com
```
 
## Notes:

- Scan only systems for which you have explicit authorization; probes can
  trigger controls or disrupt fragile devices
- SYN scanning, OS detection, and some other features require raw-packet
  privileges (commonly root/administrator)
- Powerful when paired with scripts

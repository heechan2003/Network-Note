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
-p-: all 65k ports
```
 
```text
# scan types  
-sS: SYN scan (stealth)  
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

- Aggressive scans can be noisy, avoid on networks not owned
- sudo for more accurate OS and port detection
- Powerful when paired with scripts

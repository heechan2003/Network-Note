nmap - Discover hosts, open ports, services, OS info, vulnerabilities (with scripts)
 
### Syntax:

```
nmap [options] target
```
 
### Options:

```
-p PORTS  
-F: Fast scan (top 100 ports)  
-p-: all 65k ports
```
 
```
# scan types  
-sS: SYN scan (stealth)  
-sT: TCP connect scan  
-sU: UDP scan  
-sV: Service and version detection  
-O: OS detection  
-A: Aggressive scan (OS + version + scripts + traceroute)
```
 
### Examples:

```
nmap example.com
```

```
nmap -p 22,80,443 192.168.1.5
```

```
nmap -sV example.com
```
 
### Notes:

- Aggressive scans can be noisy, avoid on networks not owned
- sudo for more accurate OS and port detection
- Powerful when paired with scripts
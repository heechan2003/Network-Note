---
type: concept
domain: foundations
status: imported
aliases:
  - Number Systems
---

# Number Systems and IPv4 Calculations

|   |   |
|---|---|
|b|binary (base 2)|
|d|decimal (base 10)|
|x|hexadecimal (base 16)|
 ![[Attachments/Foundations/Number Systems and IPv4 Calculations/Exported image 20260724140724-0.png|Binary Hexadecimal 1 JEREMYS IT LAB Ob11011011 0x ...]]

## Wildcard Masks

Inverted subnet mask

![[Attachments/Foundations/Number Systems and IPv4 Calculations/Exported image 20260724140728-1.png|11111111.11111111.11111111.00000000 255 255 255 0 ...]]

0 = must match  
1 = doesn't have to match
 
## Magic Number Method (IPv4 Subnet Calculation)

Octets - 0, 8, 16, 24, 32  
2 sqrs - 2, 4, 8, 16, 32, 64, 128, 256
 
Ex. 172.16.88.200/23  
Closest Higher Octet = 24 (3rd Octect divides subnet) / 24 - 23 (prefix) = 1  
2 ^ 1 = 2 / Lowest boundary of 3rd Octet, 88 / 88, 89  
Network address: 172.16.88.0  
Broadcast address: 172.16.89.255  
Available address: (2 * 256 (remaining octets other than 3rd Octet)) - 2 = 510

- 172.16.88.1 ~ 172.16.89.254
 
Ex. 10.50.120.33 / netmask 255.255.255.240  
256 - 240: 16 / 2^4 (magic number) / 32 - 4: 28 / prefix 28  
4th Octet / 32 to 48  
Network Address: 10.50.120.32  
Broadcast Address: 10.50.120.47  
Available Address: (16 * 1 (no remaining octets) - 2 = 14

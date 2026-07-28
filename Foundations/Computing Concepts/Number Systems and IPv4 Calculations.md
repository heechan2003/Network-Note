---
type: concept
domain: foundations
status: reviewed
aliases:
  - Number Systems
---

# Number Systems and IPv4 Calculations

| Number system | Base | Common notation example |
|---|---:|---|
| Binary | 2 | `0b1101` |
| Decimal | 10 | `13` |
| Hexadecimal | 16 | `0x0D` |
 ![[Attachments/Foundations/Number Systems and IPv4 Calculations/Exported image 20260724140724-0.png|Binary Hexadecimal 1 JEREMYS IT LAB Ob11011011 0x ...]]

## Wildcard Masks

A wildcard mask is commonly formed by taking the bitwise inverse of an IPv4 subnet mask, although some systems also allow non-contiguous wildcard masks.

![[Attachments/Foundations/Number Systems and IPv4 Calculations/Exported image 20260724140728-1.png|11111111.11111111.11111111.00000000 255 255 255 0 ...]]

0 = must match  
1 = doesn't have to match
 
## Magic Number Method (IPv4 Subnet Calculation)

Octet prefix boundaries: /0, /8, /16, /24, /32
Powers of two used for block sizes: 2, 4, 8, 16, 32, 64, 128, 256
 
Ex. 172.16.88.200/23  
The /23 prefix leaves one host bit in the third octet, so the third-octet block size is 2. The address falls in the 88-89 block.
Network address: 172.16.88.0  
Broadcast address: 172.16.89.255  
Usable host addresses: (2 × 256) - 2 = 510

- 172.16.88.1 ~ 172.16.89.254
 
Ex. 10.50.120.33 / netmask 255.255.255.240  
256 - 240 = 16, so the prefix is /28 and the fourth-octet block size is 16.
The address falls in the 32-47 block.
Network Address: 10.50.120.32  
Broadcast Address: 10.50.120.47  
Usable host addresses: 16 - 2 = 14

---
type: concept
domain: networking
status: imported
aliases:
  - IP
  - Internet Protocol Version 4
---

# Internet Protocol Version 4 (IPv4)

## IPv4 Datagram header

Headers solve loop prevention (TTL), detects error (checksum), fragment large packets

|   |   |   |
|---|---|---|
|Version number|4bits|IPv4 (0100), IPv6 (0110)|
|Header Length / IHL|4bits|Expressed in 4 bytes each, Usually 5 (minimum value / 20 bytes), 15 (maximum value / 60 bytes)|
|DSCP|6 bits|Differentiated Services Code Point, Used for QoS, prioritize delay-sensitive data|
|ECN|2 bits|Explicit Congestion Notification, provides end-to-end notifications|
|Total Length|16bits|Minimum 20, up to 65535 bytes|
|Identification|16 bits|ID of packet the fragment belongs to|
|Flags|3 bits|- Bit 0: Reserved, always 0<br>- Bit 1: Don't Fragment bit (DF bit)<br>- Bit 2: More Fragment bit (MF bit). 1 if more fragments in packet|
|Fragment Offset|13 bits|Position of the fragment within the original packet|
|TTL|8bits|Prevent loops; decrement at each hop (Recommended default: 64)|
|Protocol|8bits|Indicates upper layers (TCP = 6, UDP = 17, ICMP = 1, EIGRP = 88, OSPF = 89)|
|Checksum|16bits|Error-checking bits for header|
|Source & Dest IP|32bits||
|Options|0 - 320bits|Rarely used|
 
## IPv4 Classes

|   |   |   |   |   |
|---|---|---|---|---|
|Class A|0 - 127|0XXXXXXX|0.0.0.0 - 127.255.255.255|/ 8|
|Class B|128 - 191|10XXXXXX|128.0.0.0 - 191.255.255.255|/16|
|Class C|192 - 223|110XXXXX|192.0.0.0 - 223.255.255.255|/24|
|Class D (Multicast)|224 - 239|1110XXXX|224.0.0.0 - 239.255.255.255||
|Class E (Experimental)|240 - 255|1111XXXX|240.0.0.0 - 255.255.255.255||
 
## Fragmentation Process

- Routers split packets based on MTU (Usually 1500 bytes)
- Fields used: ID, Fragment Offset, MF (More fragments flag 0 or 1)
- Path MTU discovery: host sets DF (Don't Fragment) flag; router send ICMP "too big" message
 ![[Attachments/Networking/IPv4/Exported image 20260724103429-0.png|Screenshot 20250805 at 5.09.26 PM.png]]  

## IPv4

- Assigned by IANA
- distributed to various RIRs(Regional Internet Registries)
- Assigned to different companies
 
## Addressing Scheme

Requirements

- Address Space: Total range of IP addr available
- Subnetting
- VLAN mapping
- Static vs Dynamic Allocation

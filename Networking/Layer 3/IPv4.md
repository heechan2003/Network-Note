---
type: concept
domain: networking
status: reviewed
aliases:
  - IP
  - Internet Protocol Version 4
sources:
  - https://www.rfc-editor.org/rfc/rfc791
  - https://www.rfc-editor.org/rfc/rfc4632
---

# Internet Protocol Version 4 (IPv4)
32-bit address system to identify devices on a network
- Assigned by IANA
- distributed to various RIRs(Regional Internet Registries)
- Assigned to different companies

## IPv4 Datagram header
The header carries addressing, hop-limit, protocol, fragmentation, and other control information
- Checksum detects corruption of the IPv4 header only

| Header Field        | Size        | Description                                                                                                                               |
| ------------------- | ----------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| Version number      | 4bits       | IPv4 (0100), IPv6 (0110)                                                                                                                  |
| Header Length / IHL | 4bits       | Expressed in 4 bytes each, Usually 5 (minimum value / 20 bytes), 15 (maximum value / 60 bytes)                                            |
| DSCP                | 6 bits      | Differentiated Services Code Point, Used for QoS, prioritize delay-sensitive data                                                         |
| ECN                 | 2 bits      | Explicit Congestion Notification, provides end-to-end notifications                                                                       |
| Total Length        | 16bits      | Minimum 20, up to 65535 bytes                                                                                                             |
| Identification      | 16 bits     | ID of packet the fragment belongs to                                                                                                      |
| Flags               | 3 bits      | - Bit 0: Reserved, always 0<br>- Bit 1: Don't Fragment bit (DF bit)<br>- Bit 2: More Fragment bit (MF bit). 1 if more fragments in packet |
| Fragment Offset     | 13 bits     | Position of the fragment within the original packet                                                                                       |
| TTL                 | 8bits       | Limits forwarding loops; decremented by at least one at each router. Initial values are implementation dependent.                         |
| Protocol            | 8bits       | Indicates upper layers (TCP = 6, UDP = 17, ICMP = 1, EIGRP = 88, OSPF = 89)                                                               |
| Checksum            | 16bits      | Error-checking bits for header                                                                                                            |
| Source & Dest IP    | 32bits      |                                                                                                                                           |
| Options             | 0 - 320bits | Rarely used                                                                                                                               |
 
## Historical IPv4 Classes
Classful addressing is obsolete for modern routing
- CIDR (Classless Inter-Domain Routing) prefixes express network size (network/host boundary)

| Class                  | First-Octet Range | Leading Bits | Address Range               | Classful Prefix |
| ---------------------- | ----------------- | ------------ | --------------------------- | --------------- |
| Class A                | 0 - 127           | 0XXXXXXX     | 0.0.0.0 - 127.255.255.255   | /8              |
| Class B                | 128 - 191         | 10XXXXXX     | 128.0.0.0 - 191.255.255.255 | /16             |
| Class C                | 192 - 223         | 110XXXXX     | 192.0.0.0 - 223.255.255.255 | /24             |
| Class D (Multicast)    | 224 - 239         | 1110XXXX     | 224.0.0.0 - 239.255.255.255 |                 |
| Class E (Experimental) | 240 - 255         | 1111XXXX     | 240.0.0.0 - 255.255.255.255 |                 |
 
## Fragmentation Process
![[Attachments/Networking/IPv4/Exported image 20260724103429-0.png|Screenshot 20250805 at 5.09.26 PM.png]]
- IPv4 router can fragment a packet that exceeds the outgoing interface MTU only when the DF flag is clear
- MTU is link dependent / 1500 bytes is a common Ethernet IP MTU, not a universal value
- Fields used: ID, Fragment Offset, MF (More fragments flag 0 or 1)
- Path MTU Discovery
	- The sender sets DF
	- IPv4 router that cannot forward the packet drops it and returns an error to the sender
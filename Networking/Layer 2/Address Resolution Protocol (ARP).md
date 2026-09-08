---
type: concept
domain: networking
status: reviewed
aliases:
  - ARP
  - ARP (Address Resolution Protocol)
sources:
  - https://www.rfc-editor.org/rfc/rfc826
  - https://www.rfc-editor.org/rfc/rfc5227
---

# Address Resolution Protocol (ARP)
Resolves an IPv4 address to a link-layer address, such as an Ethernet MAC
address, on the local link.

| ARP Type     | Definition                                                             |
| ------------ | ---------------------------------------------------------------------- |
| ARP request  | Normally broadcast on the local link                                   |
| ARP response | Normally unicast to the requester; broadcast replies are also possible |
 
**Broadcast Domain:** Group of devices that receive a broadcast frame sent by any of the members
- `ffff.ffff.ffff`: Ethernet broadcast MAC address
 
1. Broadcast ARP request with target IP
2. Target responds with its MAC address
3. The mapping is cached in the ARP table. Aging behavior and timeouts vary by
   operating system and device.

![[Attachments/Networking/Address Resolution Protocol (ARP)/Exported image 20260724140625-0.png|it is a two message exchange request and reply DNS...]]  
![[Attachments/Networking/Address Resolution Protocol (ARP)/Exported image 20260724140626-1.png|ally it is a two message exchange request and repl...]]  

## Gratuitous ARP
A gratuitous ARP is an unsolicited ARP request or reply that announces the
sender's own IPv4-to-MAC mapping. RFC 5227 specifies ARP Announcements as
broadcast ARP requests with the sender and target IP fields set to the address
being announced.
- Commonly sent to the broadcast MAC address
- Can update neighboring ARP caches and switch MAC-address tables after a
  failover or address move
- Can also assist with IPv4 address-conflict detection; acceptance and cache
  update behavior vary by implementation and security policy

![[Attachments/Networking/Address Resolution Protocol (ARP)/Exported image 20260724140628-2.png|PC1 .10 ARP Reply Src IP 192.168.1.11 PC2 Dst IP 1...]]

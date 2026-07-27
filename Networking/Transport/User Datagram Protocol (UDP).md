---
type: concept
domain: networking
status: imported
aliases:
  - UDP
  - UDP (User Datagram Protocol)
---

# User Datagram Protocol (UDP)

Connectionless transport protocol

- No handshake setup (No ACKs, reordering, retransmission)
- Just sends packets (datagrams) to a destination
 
## UDP Headers

8byte header  
Source port, Dest port, Length and Internet checksum / 32bits

![[Attachments/Networking/User Datagram Protocol (UDP)/Exported image 20260724103748-0.png|Screenshot 20250804 at 5.11.07 PM.png]]  

## Multiplexing/Demultiplexing

Uses destination IP + port number / single server-side socket

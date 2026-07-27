# UDP (User Datagram Protocol)

Connectionless transport protocol

- No handshake setup (No ACKs, reordering, retransmission)
- Just sends packets (datagrams) to a destination
 
## UDP Headers

8byte header  
Source port, Dest port, Length and Internet checksum / 32bits

![Screenshot 20250804 at 5.11.07 PM.png](Exported%20image%2020260724103748-0.png)  

## Multiplexing/Demultiplexing

Uses destination IP + port number / single server-side socket
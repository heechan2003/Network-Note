---
type: concept
domain: networking
status: reviewed
aliases:
  - UDP
  - UDP (User Datagram Protocol)
sources:
  - https://www.rfc-editor.org/rfc/rfc768
  - https://www.rfc-editor.org/rfc/rfc8085
---

# User Datagram Protocol (UDP)

Connectionless transport protocol

- No handshake setup (No ACKs, reordering, retransmission)
- Just sends packets (datagrams) to a destination
 
## UDP Headers

The UDP header is 8 bytes: four 16-bit fields for source port, destination
port, length, and checksum.

- The checksum can be zero (disabled) in IPv4, although applications should
  enable it
- The checksum is required by default in IPv6; narrowly scoped zero-checksum
  exceptions exist for specific tunnel protocols

![[Attachments/Networking/User Datagram Protocol (UDP)/Exported image 20260724103748-0.png|Screenshot 20250804 at 5.11.07 PM.png]]  

## Multiplexing/Demultiplexing

The operating system normally demultiplexes a datagram using the transport
protocol and local address/port. A connected UDP socket can also be associated
with a particular peer address/port. Socket-sharing and wildcard-binding rules
are operating-system dependent.

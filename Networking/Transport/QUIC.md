---
type: concept
domain: networking
status: imported
aliases:
  - Quick UDP Internet Connection
---

# QUIC

Modern, high-performance transport layer network protocol designed by Google, standardized by IEFT to replace TCP

![[Attachments/Networking/QUIC/Exported image 20260724103839-0.png|What is QUIC protocol, and how to use through Rust...]]  

## Stream Multiplexing

QUIC treats different objects (image, css, script..) as independent streams

- TCP Head-of-Line Blocking, Entire connection frozen when packet is lost and until it is recovered
- **Stream ID:** 62-bit integer, last two bits act as a type identifier
- Limit-based flow control: Specifies max stream data limit, stop sending flag
 
## Connection Migration

Connection ID (CID): Unique identifier that stays the same even on IP or Port change

- TCP identifies connections using 4-tuple (Source IP, Source Port, Dest IP, Dest Port)
- Packet Number: Each QUIC packet gets a new number, Server sends ACK Frame with ACK range for every Nth packet number
 
## Handshake

Combined (TCP + TLS) handshake

- Initial Keys: Derived from Destination Connection ID
- Handshake Keys: Used once the server provides its certificate / parameters
- 1-RTT Handshake: First time connection, QUIC finishes the transport and crypto handshake in one round trip. Client says CLIENT-HELLO and the server responds with everything need to start sending data (Server places INITIAL ACK and HANDSHAKE packet in same UDP payload) / Then 1-RTT Keys used for actual Data transfer
- 0-RTT Resumption: Client has talked to the server before, send data in the very first data packet. Massive win for performance, requires anti-replay measure to stay secure
 
## Header Form

**Long Header (Connection Setup):**

- Pakcet Types:
    - Initial: Starts the Handshake
        - Client Initialize Client SCID, Fake Server DCID
        - Server responses Real Server SCID, DCID (Client's SCID)
        - Server Intial packet sent by server must have token length of 0
    - 0-RTT: Used for Early data before the handshake finishes
    - Handshake: Carries the bulk of the crypto exchange
    - Retry: Sent by server to perform HelloRetryRequest to prevent IP spoofing/DoS
- Content: Contains Version, DCID, SCID, Length Field
 
**Short Header (1-RTT Data)**  
Used once connection is secure, stripped down to save bytes only contains CID, packet number and a few flags / packet is encrypted

- Migration of IP address: Only available to Client

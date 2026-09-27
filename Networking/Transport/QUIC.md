---
type: concept
domain: networking
status: reviewed
aliases:
  - IETF QUIC
sources:
  - https://www.rfc-editor.org/rfc/rfc9000
  - https://www.rfc-editor.org/rfc/rfc9001
---

# QUIC
QUIC is a secure, multiplexed transport protocol over [[Networking/Transport/User Datagram Protocol (UDP)|UDP]]. It evolved from an
earlier Google protocol and was standardized by the IETF. HTTP/3 uses QUIC, but
QUIC does not universally replace [[Networking/Transport/Transmission Control Protocol (TCP)|TCP]].

![[Attachments/Networking/QUIC/Exported image 20260724103839-0.png|What is QUIC protocol, and how to use through Rust...]]  

## Stream Multiplexing
QUIC treats different objects (image, css, script..) as independent streams
- Loss of a TCP segment can delay delivery for all HTTP/2 streams sharing that TCP connection. QUIC provides independent ordered byte streams, so loss on one stream does not normally block delivery on another.
- **Stream ID:** A 62-bit integer. The two least-significant bits identify the initiator (client or server) and direction (bidirectional or unidirectional).
- **Flow control:** Receivers advertise connection and per-stream limits using frames such as `MAX_DATA` and `MAX_STREAM_DATA`. `STOP_SENDING` requests that the peer stop transmitting on a stream; it is not the flow-control limit.
 
## Connection Migration
Connection IDs allow endpoints and cooperating infrastructure to associate
packets with a connection independently of the IP-address/port four-tuple.
Endpoints can issue and retire connection IDs, so a CID need not stay constant
for the life of a connection.
- TCP identifies connections using 4-tuple (Source IP, Source Port, Dest IP, Dest Port)
- Packet numbers increase within each packet-number space and are not reused. ACK frames report one or more received packet-number ranges; acknowledgment frequency is controlled separately and is not simply "every Nth packet."
 
## Handshake
QUIC integrates transport setup with a [[Networking/Transport/Transport Layer Security (TLS)|TLS]] 1.3 handshake; it does not perform a
separate TCP handshake.
- Initial Keys: Derived from Destination Connection ID
- Handshake keys protect TLS handshake data after the Initial exchange
- **1-RTT handshake:** A new connection can normally establish transport and cryptographic state in one round trip, after which 1-RTT keys protect application data
- **0-RTT resumption:** A client with suitable state from an earlier connection can send early data immediately. That data can be replayed, so applications must restrict it to operations that are safe under replay.
 
## Header Form
**Long Header (Connection Setup):**
- Packet types:
    - Initial: Starts the Handshake
        - The client chooses an initial destination connection ID and a source connection ID; the server responds using the client's source ID as its destination ID
    - 0-RTT: Used for Early data before the handshake finishes
    - Handshake: Carries the bulk of the crypto exchange
    - Retry: A QUIC packet that lets the server validate the client's source address and limit amplification; it is distinct from TLS `HelloRetryRequest`
- Content: Contains Version, DCID, SCID, Length Field
 
**Short Header (1-RTT Data)**  
Used for 1-RTT packets after keys are available. It contains a flags byte, an
optional destination connection ID, and a protected packet number followed by
protected payload.
- A client can actively migrate a connection. A server does not initiate migration, but it can advertise a preferred address for the client to use.

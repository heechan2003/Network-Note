---
type: concept
domain: networking
status: reviewed
aliases:
  - TCP
  - TCP (Transmission Control Protocol)
sources:
  - https://www.rfc-editor.org/rfc/rfc9293
  - https://www.rfc-editor.org/rfc/rfc5681
  - https://www.rfc-editor.org/rfc/rfc6928
---

# Transmission Control Protocol (TCP)
## TCP Segment Header
![[Attachments/Networking/Transmission Control Protocol (TCP)/Exported image 20260724103751-0.png|Offsets Octet 0 1 2 3 Octet Bit 7 6 543210 7 6 5 4...]]  

## TCP Connection Management
### TCP Connection Establish (Three-way)
![[Attachments/Networking/Transmission Control Protocol (TCP)/Exported image 20260724103753-1.png|Screenshot 20250804 at 6.39.19 PM.png]]  

### TCP Connection Termination (Four-way)
![[Attachments/Networking/Transmission Control Protocol (TCP)/Exported image 20260724103754-2.png|FIN flag ACK flag FIN flag ACK flag PC1 SRV1]]  

### TCP Sequencing / Acknowledgement
![[Attachments/Networking/Transmission Control Protocol (TCP)/Exported image 20260724103756-3.png|Seq 10 this is the 3way handshakes SYN this is the...]]  

## RDT (Reliable Data Transfer) Protocol
Theoretical model used to build reliable transport protocol  
Stop-and-wait: simple data flow control method where sender transmits a data and waits for ACK

|RDT Version|Behavior|
|---|---|
|RDT1.0|Perfect channel, both client and server has reliable connection|
|RDT2.0|Uses ACK, NACK and checksum to check bit errors. Retransmits on error|
|RDT3.0|Handles Errors + Loss (introduces timers + retransmission)|
 
**RDT2.0**

![[Attachments/Networking/Transmission Control Protocol (TCP)/Exported image 20260724103758-4.png|Screenshot 20250804 at 5.24.57 PM.png]]  

**RDT3.0 Pipelining / Sliding Windows**
- Go-Back-N
    - Cumulative ACKS: Receiver indicates it has received all packets up to specific number
    - One single timer
    - Sender retransmits all unACKed packets after timeout

![[Attachments/Networking/Transmission Control Protocol (TCP)/Exported image 20260724103800-5.png|Screenshot 20250804 at 5.41.40 PM.png]]  
- Selective Repeat
    - Individual ACKs: Individually acknowledges all correctly received packets
    - Receiver buffers out-of-order packets
    - Multiple timers

![[Attachments/Networking/Transmission Control Protocol (TCP)/Exported image 20260724103805-6.png|Screenshot 20250804 at 5.47.33 PM.png]]  

## TCP Reliability
TCP views data as a byte stream (Sequence of bytes, typically each byte is an 8 bit quantity. Continuous stream of bytes not discrete packets or messages)
- ISN (Initial Sequence Number): Client and server picks a starting point for sequence numbers. Randomly chose to improve security and ambiguity
- Piggybacking: Both sides transmit / receive, sends response, request with ACKs on either side
 
## TCP Flow Control
Mechanism that allows receiver to manage the data flow from the sender to prevent data overflow
 
**RWND field (TCP header)**: Receive Window, Free buffer space is mentioned in rwnd
- Sender limits unACKed data \<= rwnd
- Stop sending if rwnd = 0
 
## TCP Congestion Control
Manages at which rate data is sent over a network
- **Congestion:** Increases loss rate, increases unnecessary retransmissions
- **CWND state variable:** A sender-side congestion limit; it is not a field in
  the TCP header
- **RWND**
- **SendBase:** The oldest unACKed byte (lowest sequence number still pending)
- **NextSeqNum:** The sequence number of the next new byte the sender can transmit
    - Window = minimum(CWND, RWND)
    - Sender can send data as long as NextSeqNum \< SendBase + Window
 
**Control Phase**

1. Slow start begins with an implementation-selected initial congestion window.
   RFC 6928 permits an upper bound of
   `min(10 × MSS, max(2 × MSS, 14,600 bytes))`; a sender may use less.
2. On each ACK: CWND += 1MSS -\> exponential growth / 1, 2, 4, 8
3. Slow start ends when `cwnd` reaches `ssthresh` (the slow-start threshold)
 
**AIMD (Additive Increase, Multiplicative Decrease)**

1. During congestion avoidance, classic TCP increases `cwnd` by roughly one
   MSS per round trip
2. On the first retransmission timeout for a loss, RFC 5681 sets `ssthresh` to
   no more than `max(FlightSize / 2, 2 × SMSS)` and resets `cwnd` to one
   full-sized segment
3. Fast retransmit/recovery behavior after duplicate ACKs depends on the
   congestion-control and recovery algorithm

![[Attachments/Networking/Transmission Control Protocol (TCP)/Exported image 20260724103808-7.png|Screenshot 20250820 at 4.41.34 PM.png]]  

## TCP Variants
|TCP Variant or Mechanism|Behavior|
|---|---|
|TCP Tahoe|CWND = 1 on timeout or 3 dup ACKS|
|TCP Reno|CWND = 1 on timeout, CWND = CWND/2 on 3 dup ACKS|
|TCP newReno|Improved Recovery|
|SACK|A TCP option and loss-recovery mechanism that reports noncontiguous received data; it is not a separate congestion-control algorithm by itself|

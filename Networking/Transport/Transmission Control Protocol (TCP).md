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
**MSS (Maximum Segment Size)**
largest TCP payload a host accepts in one segment
- advertised as an option in its SYN
- typically MTU − 40 (20-byte IPv4 header + 20-byte TCP header)
	- e.g. 1460 on a 1500-byte link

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
TCP views data as a byte stream (Sequence of bytes, typically each byte is an 8 bit quantity / Continuous stream of bytes not discrete packets or messages)
- ISN (Initial Sequence Number): Client and server picks a starting point for sequence numbers / Randomly chose to improve security and ambiguity
- Piggybacking: Both sides transmit (receive, sends response and request) with ACKs on either side

## TCP Flow Control
Receiver-driven mechanism that prevents the sender from overrunning the receiver's buffer
- RWND (Receive Window): TCP header field advertising the receiver's free buffer space
- Sender limits unACKed data to \<= RWND
- Sender stops sending when RWND = 0

## TCP Congestion Control
Sender-driven mechanism that manages the rate at which data enters the network, independent of flow control
- Congestion increases loss and causes unnecessary retransmissions

### State Variables
|Variable|Definition|
|---|---|
|CWND|Sender-side congestion limit; a state variable, not a TCP header field|
|RWND|Receiver-advertised free buffer space (TCP header field)|
|SendBase|Oldest unACKed byte (lowest sequence number still pending)|
|NextSeqNum|Sequence number of the next new byte the sender can transmit|

**Effective Window**
- `Window = minimum(CWND, RWND)`
- Sender can transmit while `NextSeqNum < SendBase + Window`

### Congestion Collapse
[[Networking/Operations/Quality of Service (QoS)#Tail Drop|Tail Drop]] discards newly arriving packets once a queue is full

**TCP Global Synchronization**
Tail drop causes every TCP sender sharing the link to shrink its window at the same time; all senders then increase their windows together, regenerating the same congestion and repeating the cycle
![[Attachments/Networking/Quality of Service (QoS)/Exported image 20260724140734-2.png|Network Global TCP window Network Global TCP windo...]]

### Slow Start
1. Sender begins with an implementation-selected initial congestion window. RFC 6928 permits an upper bound of `min(10 × MSS, max(2 × MSS, 14,600 bytes))`; a sender may use less
2. On each ACK: `cwnd` += 1 MSS -> exponential growth per RTT (1, 2, 4, 8, ...)
3. Slow start ends when `cwnd` reaches `ssthresh` (the slow-start threshold)

### Congestion Avoidance (AIMD)
Additive Increase, Multiplicative Decrease
1. Once past `ssthresh`, classic TCP increases `cwnd` by roughly one MSS per round trip (additive increase)
2. On the first retransmission timeout for a loss, RFC 5681 sets `ssthresh` to no more than `max(FlightSize / 2, 2 × SMSS)` and resets `cwnd` to one full-sized segment (multiplicative decrease)
3. Fast retransmit/recovery behavior after duplicate ACKs depends on the congestion-control and recovery algorithm

### Loss-Based Variants
|TCP Variant or Mechanism|Behavior|
|---|---|
|TCP Tahoe|CWND = 1 on timeout or on 3 duplicate ACKs|
|TCP Reno|CWND = 1 on timeout; CWND = CWND / 2 on 3 duplicate ACKs (fast recovery)|
|TCP NewReno|Improved fast recovery for multiple losses within one window|
|SACK|TCP option and loss-recovery mechanism reporting noncontiguous received data; not a separate congestion-control algorithm by itself|

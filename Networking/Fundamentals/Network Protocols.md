---
type: concept
domain: networking
status: imported
aliases:
  - Network Protocol
---

# Network Protocols

Set of rules defining how data should be communicated between over a network
 
## Standard

An agreed-upon specification that describes how a protocol or technology should work
 
## IEEE (Institute of Electrical and Electronics Engineers)

Develops many of the technologies used on local area networks

- Ethernet (802.3)
- Wi-Fi (802.11)
 
## IETF (Internet Engineering Task Force)

Open Community that defines protocols used on the internet

- TCP, IP, UDP, HTTP, DNS, etc
- Publishes standards in documents called RFCs (Requests for Comments)
 
## Network Speed

Casual term used to describe either Bandwidth or Throughput
 
### Bandwidth

Measured in bits per second Kbps, Mbps, Gbps, etc

![[Attachments/Networking/Network Protocols/Exported image 20260724140717-0.png|1 kilobit Kb 1,000 bits 1 megabit Mb 1,000,000 bit...]]

- Speed mismatch will cause the link to stay down
 
### Throughput

Rate of successful data delivery (bits/sec)

- Instantaneous: rate at given point of time
- Average: rate over longer period of time

![[Attachments/Networking/Network Protocols/Exported image 20260724140719-1.png|Screenshot 20250803 at 9.01.05 PM.png]]

### Duplex

|   |   |
|---|---|
|Half-duplex|Device can't send and receive data at the same time (e.g. hub)|
|Full-duplex|Communication mode where data can be sent and received simultaenously|

- Duplex mismatch will cause the link to be up but with collision
 
### Speed / Duplex Autonegotiation

![[Attachments/Networking/Network Protocols/Exported image 20260724140720-2.png|SpeedDuplex Autonegotiation Jeremys Autonegotiatio...]]

Auto negotiation on Cisco-device interfaces by default
 
Non-Autonegotiation

- Speed Detection is possible
- 10Mbps, 100Mbps: Switched to default Half-duplex

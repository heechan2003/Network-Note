---
type: concept
domain: networking
status: reviewed
aliases:
  - Network Protocol
---

# Network Protocols
A set of rules defining how data is communicated over a network.
 
## Standard
An agreed-upon specification that describes how a protocol or technology should work
 
## IEEE (Institute of Electrical and Electronics Engineers)
Develops many of the technologies used on local area networks
- Ethernet (802.3)
- Wi-Fi (802.11)
 
## IETF (Internet Engineering Task Force)
Open Community that defines protocols used on the internet
- TCP, IP, UDP, HTTP, DNS, etc
- Publishes technical documents called RFCs (Requests for Comments); RFCs have
  several statuses, and not every RFC is an Internet Standard
 
## Network Speed
Casual term used to describe either Bandwidth or Throughput
 
### Bandwidth
Measured in bits per second Kbps, Mbps, Gbps, etc

![[Attachments/Networking/Network Protocols/Exported image 20260724140717-0.png|1 kilobit Kb 1,000 bits 1 megabit Mb 1,000,000 bit...]]
- If two interfaces cannot agree on a common speed, the link may stay down
 
### Throughput
Rate of successful data delivery (bits/sec)
- Instantaneous: rate at given point of time
- Average: rate over longer period of time

![[Attachments/Networking/Network Protocols/Exported image 20260724140719-1.png|Screenshot 20250803 at 9.01.05 PM.png]]

### Duplex
|Duplex Mode|Description|
|---|---|
|Half-duplex|Device can't send and receive data at the same time (e.g. hub)|
|Full-duplex|Communication mode where data can be sent and received simultaneously|
- A duplex mismatch can leave the link up while causing poor performance,
  late collisions on the half-duplex side, and FCS errors on the full-duplex
  side
 
### Speed / Duplex Autonegotiation
![[Attachments/Networking/Network Protocols/Exported image 20260724140720-2.png|SpeedDuplex Autonegotiation Jeremys Autonegotiatio...]]

Autonegotiation is the normal default on modern Ethernet interfaces and selects
the best mutually supported parameters.
 
Non-Autonegotiation
- Some 10/100-Mb/s interfaces can detect speed through parallel detection, but
  they cannot infer duplex this way; historically, this could cause a
  half-duplex fallback and a duplex mismatch
- 1000BASE-T normally relies on autonegotiation for required link parameters

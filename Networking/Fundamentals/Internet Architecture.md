---
type: concept
domain: networking
status: imported
aliases:
  - Internet
---

# Internet Architecture

## Internet

Interconnected ISPs

### ISP

Internet Service Providers, provides web access to businesses and consumers

- Access ISPs: connect users
- Regional ISPs: cluster access ISPs
- Tier 1 ISPs: global backbone networks (e.g. AT&T, NTT)
 
### IXP

Internet exchange points; connects different ISPs e.g. data centers, CDNs
 
### AS

Autonomous system, collection of interconnected IP networks (Fundamental building blocks of the internet)
 
### Edge

Includes access networks (home, mobile phone, enterprises)
 
### Core

Network of interconnected routers
 
### Access Networks

Telecommunications network that connect end-users (edges) to their core
 
### Server

- Handles requests from multiple workstations at the same time
- Runs Applications that send and retrieve data for workstations that make requests
- Virtual Server Clustering to acheive redundancy
- SMTP (SMTP/emails), FTP (FTP), RADIUS (User authorization and authentication), Web Servers (HTTP/HTTPS)
 
|   |   |
|---|---|
|DSL|Uses telephone lines; asymmetric (unbalanced) speed|
|Cabel|Uses coaxial cable|
|Fiber|High speed, pulses of light through thin strands of glass/plastic|
|Wireless|WiFi, 4g/5g|
|Enterprise networks|Mix of wired (Ethernet) and wireless|

## Internet Layered Architecture
 ![[Attachments/Networking/Internet Architecture/Exported image 20260724140640-0.png|Screenshot 20250803 at 9.11.17 PM.png]]

|   |   |
|---|---|
|Application|Network service to users and apps (HTTP, SMTP/emaill, FTP)|
|Transport|Ensures reliable and fast delivery of data between programs running on devices (TCP/UDP)|
|Network|Handles routing: fining path or data from sender to receiver across internet (IP-internet protocol)|
|Link|Moves data within the same network (Ethernet, WiFi) / local connection|
|Physical|Transfers actual bits over physical medium (wires, cable, fiber, air)|
 
### OSI Model

![[Attachments/Networking/Internet Architecture/Exported image 20260724140642-1.png|7 layer Protocol Stack Client Server Communication...]]

**7 Layers**

1. Physical Layer
2. Data Link Layer
3. Network Layer
4. Transport Layer
5. Session Layer
6. Presentation Layer
7. Application Layer
 
**Purposes**

- Defines the network function that occur at each layer
- Facilitates an understanding of how information travels throughout a network
 
## TCP/IP

![[Attachments/Networking/Internet Architecture/Exported image 20260724140644-2.png|Web server File server Application Transport Port ...]]

### Encapsulation / Decapsulation

![[Attachments/Networking/Internet Architecture/Exported image 20260724140650-3.png|PC1 SRV1 5 Data Application 5 4 Decapsulate L4 hea...]]

### PDU (Protocol Data Unit)

|   |   |
|---|---|
|Segment / Datagram|Layer 4 PDU|
|Packet|Layer 3 PDU|
|Frame|Layer 2 PDU|
 
### Payload

Contents of each PDU excluding the layer's header

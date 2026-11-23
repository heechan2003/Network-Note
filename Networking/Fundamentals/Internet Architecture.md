---
type: concept
domain: networking
status: reviewed
aliases:
  - Internet
sources:
  - https://www.iana.org/assignments/as-numbers/as-numbers.xhtml
  - https://www.rfc-editor.org/rfc/rfc6996
  - https://www.rfc-editor.org/rfc/rfc6793
---

# Internet Architecture
## Internet
Interconnected ISPs, network of ASes (ISPs, universities, companies)

### ISP
Internet service providers provide Internet access to businesses and consumers.
- Access ISPs: connect users
- Regional ISPs: cluster access ISPs
- Tier 1 ISPs: global backbone networks (e.g. AT&T, NTT)

ISPs control
- Which path outgoing traffic uses
- Which traffic they allow IN
- How they balance loads across links
 
### IXP
Internet exchange points are shared infrastructure where networks such as ISPs,
content providers, and CDNs exchange traffic.
 
### AS
An autonomous system is a group of IP networks operated by one or more entities
under a common administration and routing policy
- fundamental building blocks of the Internet
- AS Number: 16-bit (2-byte) or 32-bit (4-byte)

**Public AS numbers**
assigned by RIRs and globally unique, required to advertise prefixes to the internet

**Private AS numbers**
64512 - 65534 (16-bit) and 4200000000 - 4294967294 (32-bit)
free to use internally but must not appear in Internet routes

**Reserved**
0, 23456 (AS_TRANS for 4-byte AS compatibility), 64496 - 64511 (documentation), 65535, 4294967295
 
### Edge
Includes access networks (home, mobile phone, enterprises)
 
### Core
Network of interconnected routers
 
### Access Networks
Telecommunications networks that connect end users at the edge to a provider's
core network.
 
### Server
- Handles requests from multiple workstations at the same time
- Runs applications that send and retrieve data for clients
- Virtual-server clustering can provide redundancy
- Examples include mail (SMTP), file-transfer (FTP), authentication and authorization (RADIUS), and web (HTTP/HTTPS) servers

| Access Technology   | Description                                                       |
| ------------------- | ----------------------------------------------------------------- |
| DSL                 | Uses telephone lines; asymmetric (unbalanced) speed               |
| Cable               | Uses coaxial cable                                                |
| Fiber               | High speed, pulses of light through thin strands of glass/plastic |
| Wireless            | WiFi, 4g/5g                                                       |
| Enterprise networks | Mix of wired (Ethernet) and wireless                              |
## Internet Layered Architecture
![[Attachments/Networking/Internet Architecture/Exported image 20260724140640-0.png|Screenshot 20250803 at 9.11.17 PM.png]]

| Layer       | Function                                                                                                                          |
| ----------- | --------------------------------------------------------------------------------------------------------------------------------- |
| Application | Network services for users and applications (HTTP, SMTP/email, FTP)                                                               |
| Transport   | Provides process-to-process communication services, which may include reliability, flow control, and congestion control (TCP/UDP) |
| Network     | Handles addressing and routing data from sender to receiver across interconnected networks (IP)                                   |
| Link        | Moves data within the same network (Ethernet, WiFi) / local connection                                                            |
| Physical    | Transfers actual bits over physical medium (wires, cable, fiber, air)                                                             |
 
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
- Defines the network functions that occur at each layer
- Facilitates an understanding of how information travels throughout a network
 
### TCP/IP
![[Attachments/Networking/Internet Architecture/Exported image 20260724140644-2.png|Web server File server Application Transport Port ...]]

### Encapsulation / Decapsulation
![[Attachments/Networking/Internet Architecture/Exported image 20260724140650-3.png|PC1 SRV1 5 Data Application 5 4 Decapsulate L4 hea...]]


| PDU (Protocol Data Unit) | Layer       |
| ------------------------ | ----------- |
| Segment / Datagram       | Layer 4 PDU |
| Packet                   | Layer 3 PDU |
| Frame                    | Layer 2 PDU |

## RIR (Regional Internet Registries)
Distributed ip addresses to different regions

|Region|Regional Internet Registry|
|---|---|
|Africa|AFRINIC|
|Asia-Pacific|APNIC|
|North America|ARIN|
|Latin America|LACNIC|
|Europe, Middle/Central Asia|RIPE NCC|
 
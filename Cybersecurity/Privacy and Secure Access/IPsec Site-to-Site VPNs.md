---
type: concept
domain: cybersecurity
status: imported
aliases:
  - IPSec (Site-to-Site)
---

# IPsec Site-to-Site VPNs

VPN between two devices used to connect two sites together over the internet

- VPN tunnel is created bewteen two devcies, encapsulate the original IP packet with a VPN header and a new IP header
- Original packet is encrypted before being encapsulated with the new header
- Only between two tunnel endpoints
- Only Unicast / Doesn't support Brodacast and Multicast traffic: OSPF not available
 
## SA (Security Association)

Security association established before sending data from sending to receiving entity

- State information about SA maintained by each entity
    - TCP endpoints also maintain state info
    - IP is connectionless
    - IPSec is connection oriented

![[Attachments/Cybersecurity/IPsec Site-to-Site VPNs/Exported image 20260724140908-0.png|headquarters Internet branch office 200.168.1.100 ...]]

### SAD (Security Association Database)

Endpoint holds SA state in SAD, where it can locate them during processing

- R1 accesses SAD to determine how to process datagrams
- IPSec datagrams arrives to R2, R2 examines SPI in IPSec datagram, indexes SAD with SPI, and processes datagram accordingly
 
**SAD Entry Parameters**

- Sequence number counter
- IPSec mode
    - AH Information
    - ESP Information
- Lifetime of the SA
 
### IKEv2: Interent Key Exchange / RFC7296

Replacement for manual establishment of IPSec SAs in IPSec Endpoints

- Similar to TLS handshake: Exchange for algos, secret keys, SPI numbers
 
## IPSec Formats

Set of formats to implement security
 
### ESP (Encapsulating Security Payload) / RFC4303

Supports confidentiality using encrypted IP packets, data integrity, and source authentication
 
### AH (Authentication Header) / RFC4302

Applications that doesn't need confidentiality, supports data integrity, source authentication
 
## Operation Mode

![[Attachments/Cybersecurity/IPsec Site-to-Site VPNs/Exported image 20260724140910-1.png|Formats Transport mode Transport mode with AH with...]]

### Transport Mode

Protects IP payload received from layers above (Higher layer TCP, UDP, ICMP..)

- IP header not encrypted
 
### Tunneling Mode

All of IP including header etc. is encapsulated

- New IP header added by Firewall/Routers
- EndHost IPSec aware or Edge routers/firewalls IPSec aware

![[Attachments/Cybersecurity/IPsec Site-to-Site VPNs/Exported image 20260724140912-2.png|encrypted, cant be read VPN IP Header Header Route...]] ![[Attachments/Cybersecurity/IPsec Site-to-Site VPNs/Exported image 20260724140913-3.png|enchilada authenticated encrypted new IP ESP origi...]]

**Office A Router Convert original datagram to IPSec datagram**

1. Appends back of original datagram an ESP field trailer
2. Encrypts result using algorithm & key specified by SA
3. Appends to front of encrypted quantity the ESP header creating enchilada
4. Creates Authentication HMAC over whole enchilada appends to back of enchilada
5. Creates new IP header, with all IPv4 header fields, appends before payload
 
ESP Trailer:

- Padding for block ciphers
- Next header points to original IP header

ESP Header:

- SPI (Security Parameter Index), ID for SA
- Sequence Number to thwart replay attacks

ESP Auth:

- MAC created with secret shared key (HMAC)
 
**GRE (Generic Routing Encapsulation) over IPSec**  
Original packet encapsulated by GREn header and new IP header  
new GRE Packet then encapsulated within an IPSec VPN header and new IP header

- Able to encapsulate wide variety of Layer 3 protocols / Multicast, broadcast
 
## SPD (Security Policy Database)

For given datagram, indicates what to do with arriving datagram

- If it should use IPSec
- Which SA to use: Decided via source/dest IP addresses, protocol number  ![[Attachments/Cybersecurity/IPsec Site-to-Site VPNs/Exported image 20260724140918-4.png|IPSec Outbound Processing Outbound IP packet e.g.,...]]
![[Attachments/Cybersecurity/IPsec Site-to-Site VPNs/Exported image 20260724140920-5.png|IPSec Inbound Processing Deliver packet to higher ...]]

## DMVPN (Dynamic Multipoint VPN)

Allows routers to dynamically create a full mesh of IPsec tunnels without having to manually configure every single tunnel

- Configuration Simplicity of hub-and-spoke, Efficiency of direct spoke-to-spoke communication

![[Attachments/Cybersecurity/IPsec Site-to-Site VPNs/Exported image 20260724140921-6.png|2 The hub router gives each router 1 Configure IPs...]]

---
type: concept
domain: networking
status: reviewed
aliases:
  - WAN
  - Wide Area Network
---

# Wide Area Network (WAN)
Network that connects sites or users across a broader geographic or provider
infrastructure. A WAN can use private services, the public Internet, or both.
- In enterprise networking, the term often refers to connectivity among
  offices, data centers, cloud environments, and remote users
 
## WAN Connections
### Leased Line
Dedicated provider service connecting two endpoints.
- Legacy leased lines often used synchronous serial links with PPP or HDLC;
  modern services may use Ethernet, wavelengths, or other provider handoffs
- Cost, installation lead time, and speed depend on provider and service level;
  a leased line is not inherently slow
 
**Leased Line Standard**

|Digital Carrier|Bit Rate|
|---|---|
|T1|1.544 Mbps bandwidth|
|T2|6.312 Mbps bandwidth|
|T3|44.736 Mbps bandwidth|
|E1|2.048 Mbps bandwidth|
|E2|8.448 Mbps bandwidth|
|E3|34.368 Mbps bandwidth|
 
### DSL (Digital Subscriber Line)
Provide Internet connectivity to customer over phone lines / can share phone lines already installed in most homes  
**DSL Modem (Modulator-demodulator):** Convert data into a format suitable to be sent over the phone line
 
### Cable Internet
Provides internet access via the same CATV (Cabel Television) line used for TV service  
**Cable Modem:** Convert data into a format suitable to be sent over cable line
- Common in areas served by cable broadband; availability and suitability vary

### WAN over Ethernet (Fiber)
![[Attachments/Networking/Wide Area Network (WAN)/Exported image 20260724140805-4.png|Data Center Ethernet Fiber Office A SERVICE PROVID...]]

### WAN over Shared Infrastructure (Internet VPN)
![[Attachments/Networking/Wide Area Network (WAN)/Exported image 20260724140807-5.png|Physical connection Data Center to Internet IPsec ...]]
 
## MPLS (Multi Protocol Label Switching) VPN
MPLS provider networks can carry isolated VPN services for many customers over
shared infrastructure.
 
### Terms
- CE (Customer Edge) Router
    - Does not normally participate in the provider's MPLS label-switched core
    - For a Layer 3 VPN, the CE and PE can exchange routes using static routing,
      BGP, OSPF, or another supported protocol
    - A Layer 2 VPN presents a Layer 2 service whose customer-facing topology
      depends on the service
- PE (Provider Edge) Router
    - Maintains customer VPN state and exchanges customer routes according to
      the service design
- P (Provider Core) Router
 
### Operation
- An ingress PE receives a customer packet or frame and imposes the labels
  needed for the service and transport
- Core P routers normally forward labeled packets using label tables; egress PE
  processing removes labels and delivers customer traffic
- Access to an MPLS VPN can use provider-supported Ethernet, optical, serial,
  or other last-mile services
 
**Layer 3 MPLS VPN**
![[Attachments/Networking/Wide Area Network (WAN)/Exported image 20260724103530-1.png|SERVICE PROVIDER CE PE P PE CE Office A T Office B...]]
CE and PE form routing protocol peers
 
**Layer 2 MPLS VPN**
![[Attachments/Networking/Wide Area Network (WAN)/Exported image 20260724103531-2.png|CE CE Office A Office B OSPF OSPF]]
For a Layer 2 VPN, CE devices can appear to share a Layer 2 segment and may form
routing adjacencies directly. The provider core is logically transparent to
that customer Layer 2 service.

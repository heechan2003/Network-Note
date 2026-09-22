---
type: concept
domain: networking
status: reviewed
aliases:
  - MPLS
  - MPLS VPN
  - Multiprotocol Label Switching
---

# Multiprotocol Label Switching (MPLS)
MPLS provider networks can carry isolated VPN services for many customers over
shared infrastructure
 
## Terms
- CE (Customer Edge) Router
    - Does not normally participate in the provider's MPLS label-switched core
    - For a Layer 3 VPN, the CE and PE can exchange routes using static routing, BGP, OSPF, or another supported protocol
    - A Layer 2 VPN presents a Layer 2 service whose customer-facing topology depends on the service
- PE (Provider Edge) Router
    - Maintains customer VPN state and exchanges customer routes according to the service design
- P (Provider Core) Router
 
## Operation
- An ingress PE receives a customer packet or frame and imposes the labels needed for the service and transport
- Core P routers normally forward labeled packets using label tables; egress PE processing removes labels and delivers customer traffic
- Access to an MPLS VPN can use provider-supported Ethernet, optical, serial, or other last-mile services
 
**Layer 3 MPLS VPN**
![[Attachments/Networking/Multiprotocol Label Switching (MPLS)/Exported image 20260724103530-1.png|SERVICE PROVIDER CE PE P PE CE Office A T Office B...]]
CE and PE form routing protocol peers
 
**Layer 2 MPLS VPN**
![[Attachments/Networking/Multiprotocol Label Switching (MPLS)/Exported image 20260724103531-2.png|CE CE Office A Office B OSPF OSPF]]
For a Layer 2 VPN, CE devices can appear to share a Layer 2 segment and may form
routing adjacencies directly. The provider core is logically transparent to
that customer Layer 2 service.

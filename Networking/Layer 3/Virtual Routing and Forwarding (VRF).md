---
type: concept
domain: networking
status: reviewed
aliases:
  - VRF
  - Virtual Routing and Forwarding
---

# Virtual Routing and Forwarding (VRF)

Used to divide a single router into multiple virtual routers

- Similar to how VLANs are used to divide a single switch (LAN) into multiple virtual switches (VLANs)
- Commonly used to facilitate MPLS
- Allow one device to carry traffic from multiple customers
    - Each traffic is isolated
    - IP address overlap without issue
 
## Operation

![[Attachments/Networking/Virtual Routing and Forwarding (VRF)/Exported image 20260724103534-0.png|.10 192.168.1.024 .1 R1 1 192.168.2.024 10 GOO VRF...]]

- Layer 3 interfaces and VRF-aware routing processes are associated with a
  specific VRF instance
- A separate routing and forwarding table is maintained for each VRF
- Router Interfaces, SVI & Routed ports on multilayer switches can be configured in a VRF
- Traffic in one VRF is not forwarded through another VRF by default
    - Deliberate route leaking and policy can provide controlled inter-VRF
      connectivity

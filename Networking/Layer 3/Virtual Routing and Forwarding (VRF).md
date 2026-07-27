---
type: concept
domain: networking
status: imported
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

- Interfaces (Layer 3) & routers are configured to be in specific VRF instance
- Separated routing tables created for each VRF
- Router Interfaces, SVI & Routed ports on multilayer switches can be configured in a VRF
- Traffic in one VRF can't be forwared out of an interface in another VRF
    - VRF Leaking configured to allow traffice to pass between VRFs

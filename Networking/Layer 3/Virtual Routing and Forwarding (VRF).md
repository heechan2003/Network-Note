---
type: concept
domain: networking
status: reviewed
aliases:
  - VRF
  - Virtual Routing and Forwarding
sources:
  - https://www.cisco.com/c/en/us/td/docs/routers/ios/config/17-x/ip-routing/b-ip-routing/m_mp-multi-vrf-vrf-lite.html
  - https://www.cisco.com/c/en/us/td/docs/routers/ios/config/17-x/ip-routing/b-ip-routing/m_irg-basic-net-0.html
---

# Virtual Routing and Forwarding (VRF)
Used to divide a single router into multiple virtual routers
- Similar to how VLANs are used to divide a single switch (LAN) into multiple virtual switches (VLANs)
- Used by [[Networking/Layer 3/Multiprotocol Label Switching (MPLS)|MPLS]] Layer 3 VPNs / VRF-Lite provides separation without MPLS
- Allows one device to carry traffic from multiple customers
    - Each traffic is isolated
    - IP address overlap without issue
 
## Operation
![[Attachments/Networking/Virtual Routing and Forwarding (VRF)/Exported image 20260724103534-0.png|.10 192.168.1.024 .1 R1 1 192.168.2.024 10 GOO VRF...]]
- Layer 3 interfaces and VRF-aware routing processes are associated with a specific VRF instance
- The global routing table is the default routing context and is separate from each named VRF
- A separate routing and forwarding table is maintained for each VRF
- The ingress interface selects the VRF whose routing and forwarding tables are used for the destination lookup
- Router Interfaces, SVI & Routed ports on multilayer switches can be configured in a VRF
- Traffic in one VRF is not forwarded through another VRF by default
	- Deliberate route leaking and policy can provide controlled inter-VRF connectivity
- Routing protocols and neighbor relationships operate within a specific VRF rather than automatically using the global routing table

## VRF-Lite
VRF-Lite provides local routing-table separation without MPLS or MP-BGP
- Each participating device must configure the required VRFs, interfaces, and VRF-aware routing
- VRF-Lite does not automatically exchange routes between VRFs or transport VRF identity across a provider network

## RD and RT
- **Route Distinguisher (RD):** Makes overlapping customer prefixes unique when they are carried as VPN routes; it does not control route import or export
- **Route Target (RT):** Extended community that controls which VRFs import or export VPN routes
- Basic local VRF-Lite isolation does not depend on route targets. An RD may still be required by a platform or VRF-aware routing feature


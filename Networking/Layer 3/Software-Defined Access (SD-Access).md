---
type: concept
domain: networking
status: reviewed
aliases:
  - SD-Access
  - Software-Defined Access
  - Cisco SD-Access
---

# Software-Defined Access (SD-Access)
LAN Architecture / Cisco software defined solution for automating campus LANs
- Overlay over a routed Underlay: VLXLAN tunnels over IP fabric
- Control Plane mapping endpoints to locations
- Policy decoupled from topology: group identity rather than subnet/VLAN/Address
- Centralized automation and assurance
![[Software-Defined Access (SD-Access)-img-20260922-164423.png]]
 
## Fabric
Combination of the overlay and the underlay, physical and virtual network as a whole
![[Attachments/Networking/SD-Access/Exported image 20260724140832-7.png|Fabric VXLAN Tunnel]]

### Nodes

| Node Type     | Role                                                                                 |
| ------------- | ------------------------------------------------------------------------------------ |
| Edge nodes    | Connect end hosts                                                                    |
| Control nodes | use LISP (Locator ID Separation Protocol) to perform various control plane functions |
| Border nodes  | Connect devices outside of SD-Access domains, ie WAN routers                         |
 
### Underlay
Underlying physical network of devices and connections which provide IP connectivity
- Data plane based on VXLAN (Virtual Extensible LAN) tunnels

**Deployments**
- Brownfield deployment: Introduces SD-Access into an existing network
- Greenfield deployment: Builds a new underlay provisioned by Catalyst Center
    - All switches are layer 3, uses IS-IS as routing protocol
    - Links between switches are routed ports / no STP needed
    - Edge nodes acts as default gateway of end hosts (routed access layer)
![[Attachments/Networking/SD-Access/Exported image 20260724140826-3.png|SDAccess Underlay ISIS ISIS ISIS ISIS ISIS All lay...]]

### Overlay
Virtual network built on top of the physical underlay network
- LISP provides the control plane of SD-Access
	- A list of mappings of EIDs (Endpoint Identifiers) to RLOCs (Routing Locators)
	- EIDs identify end hosts connected to edge switches, RLOC identify the edge switch which can be used to reach end hosts
- Cisco TrustSec provides group-based segmentation and policy

**Operation**
![[Attachments/Networking/SD-Access/Exported image 20260724140828-4.png|PC2 is reachable via SW2. PC1 SW1 SW2 PC2 SW3 Cont...]]
SW2 tells SW3 (Control Node) that PC 2 is reachable

![[Attachments/Networking/SD-Access/Exported image 20260724140829-5.png|Dst PC2 PC2 is reachable via SW2. PC1 SW1 SW2 PC2 ...]]
The control node returns the endpoint-to-edge mapping to SW1; it does not
communicate directly with PC1

![[Attachments/Networking/SD-Access/Exported image 20260724140830-6.png|Dst PC2 VXLAN Tunnel PC1 SW1 SW2 PC2 SW3 Control n...]]
VXLAN tunnel built between SW1 and SW2
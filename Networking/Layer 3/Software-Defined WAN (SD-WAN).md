---
type: concept
domain: networking
status: draft
aliases:
  - SD-WAN
  - Software-Defined WAN
  - Cisco Catalyst SD-WAN
---

# Software-Defined WAN (SD-WAN)
WAN architecture / centrally defined policy builds and controls encrypted overlay and forwards application over path
- Overlay over any underlay: tunnels abstract transport
- Centralized Policy: Intent is defined in controller, distributed to edges
- Application-aware Forwarding: Paths are probed continuously for loss, latency, and jitter / traffic placed per application not per static route
- Orchestrated Edges: Devices onboard and receive configuration automatically

![[Software-Defined WAN (SD-WAN)-img-20260922-151642.png]]

## Cisco SD-WAN (Viptela)
![[Software-Defined WAN (SD-WAN)-img-20260922-173110.png]]

| Aspect      | Benefit                                                                                  | Limitation                                                                              |
| ----------- | ---------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| Transport   | MPLS, broadband, and LTE or 5G all carry the same overlay                                | No end-to-end QoS or SLA over circuits the enterprise does not own                      |
| Reliability | BFD measures loss, latency, and jitter per tunnel and steers traffic before a link fails | Internet circuits still carry higher and more variable packet loss than private WAN     |
| Management  | Policy is built once in vManage and pushed to every site                                 | Tunnels keep forwarding without the controllers, but policy and new reachability stop   |
| Security    | Segmentation and encryption by default, without building IPsec or VPNs by hand           | Encapsulation hides the underlay path, making troubleshooting harder                    |
| Deployment  | Zero-touch provisioning brings new sites online                                          | Subscription licensing and controller infrastructure offset part of the circuit savings |

### vManage
![[Software-Defined WAN (SD-WAN)-img-20260922-173134.png]]
Management Plane of the architecture / Network Mangement System (NMS) to configure and manage entire SD-WAN solution
- GUI or [[Automation/Network Programmability/REST API|REST API]] to access
- Create device configuration and network policies
- Alerts events or outages
- Only available as VMs

### vSmart
Control plane of the architecture
- Advertise routes, security and policy information
- Implements policies configured through vManage
- Only available as VMs

**Overlay Management Protocol (OMP)**
Proprietary routing protocol that distributes overlay reachability
- Runs inside the DTLS/TLS control connection between each edge device and vSmart
- Edge devices peer only with vSmart / Hub and Spoke Topology
- Advertises prefixes, next hops, encryption keys, and the policy needed to build and maintain the fabric
- Centralized policy is applied to OMP advertisements before they reach the edge devices, so filtering or modifying them changes the fabric topology itself
- Edge devices then build IPsec tunnels directly to each other

### vBond
Orchestration plane of the architecture / authenticates vSmart controllers and vEdge routers and coordinates connectivity
- Tells vEdge routers how to connect to vManage and vSmart controllers
- Requires public IP address that all devices can connect to
- Available as hardware or VMs

### vEdge
Data plane of the architecture / Software or hardware routers
- Connected to vSmart controller through DTLS connection
- Available as hardware or VMs

**Hardware Options**
- Viptela vEdge
- Cisco ISR / ASR
- Cisco ENCS

**Software Options**
- vEdge Cloud
- Cisco Cloud Services Router (CSR)

### vAnalytics
Optical analytics service for applications and infrastructure of SD-WAN
- forecasting, recommendation about traffic and SD-WAN connections
- Information used for upgrade or downgrade of WAN connections

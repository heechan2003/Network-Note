---
type: concept
domain: networking
status: draft
aliases:
  - SD-WAN
  - Software-Defined WAN
  - Cisco Catalyst SD-WAN
sources:
  - https://developer.cisco.com/docs/sdwan/authentication/
  - https://developer.cisco.com/docs/sdwan/basic-management-examples/
  - https://developer.cisco.com/docs/sdwan/device-inventory/
  - https://www.cisco.com/c/en/us/td/docs/solutions/CVD/SDWAN/cisco-sdwan-design-guide.html
  - https://www.cisco.com/c/en/us/td/docs/routers/sdwan/configuration/sdwan-xe-gs-book/cisco-sd-wan-overlay-network-bringup.html
---

# Software-Defined WAN (SD-WAN)
WAN architecture / centrally defined policy builds and controls encrypted overlay and forwards application over path
- Overlay over any underlay: tunnels abstract transport
- Centralized Policy: Intent is defined in controller, distributed to edges
- Application-aware Forwarding: Paths are probed continuously for loss, latency, and jitter / traffic placed per application not per static route
- Orchestrated Edges: Devices onboard and receive configuration automatically

![[Software-Defined WAN (SD-WAN)-img-20260922-151642.png]]

## Cisco Catalyst SD-WAN (Viptela)
![[Software-Defined WAN (SD-WAN)-img-20260922-173110.png]]

| Aspect      | Benefit                                                                                  | Limitation                                                                                                  |
| ----------- | ---------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| Transport   | MPLS, broadband, and LTE or 5G all carry the same overlay                                | No end-to-end QoS or SLA over circuits the enterprise does not own                                          |
| Reliability | BFD measures loss, latency, and jitter per tunnel and steers traffic before a link fails | Internet circuits still carry higher and more variable packet loss than private WAN                         |
| Management  | Policy is built once in SD-WAN Manager and pushed to every site                          | OMP graceful restart keeps tunnels forwarding without the controllers, but policy and new reachability stop |
| Security    | Segmentation and encryption by default, without building IPsec or VPNs by hand           | Encapsulation hides the underlay path, making troubleshooting harder                                        |
| Deployment  | Zero-touch provisioning brings new sites online                                          | Subscription licensing and controller infrastructure offset part of the circuit savings                     |

### Device Identity
| Identifier        | Role                                                                                                                     |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------ |
| System IP         | Unique per-device ID in IPv4 / identifies the device in OMP and TLOCs                                                    |
| Site ID           | Number for a physical location shared by every device there / edges with the same site ID build no tunnels to each other |
| Organization name | Fabric-wide name that must match on every device and in its certificate                                                  |
- Configured under `system` on every device, controllers included
- Centralized policy targets sites by site ID through site lists

### SD-WAN Manager
![[Software-Defined WAN (SD-WAN)-img-20260922-173134.png]]
Management Plane of the architecture / Network Management System (NMS) to configure and manage entire SD-WAN solution
- formerly vManage
- GUI or [[Automation/Network Programmability/REST API|REST API]] to access
- Southbound: [[Automation/Network Programmability/NETCONF and RESTCONF|NETCONF]] (XML) provisions WAN Edge devices inside DTLS/TLS control connections
- Create device configuration and network policies
- Alerts events or outages
- Upgrades device software centrally
- Only available as VMs

**REST API Session Login**
- Session expires after 30 minutes idle or 24 hours total
- Release 20.18.1 and later also support JWT login at `/jwt/login`: one response carries both the access token and the XSRF token

Every call goes to `https://<sd-wan-manager>/dataservice/<resource>`
1. POST to `/j_security_check` with Content-Type `application/x-www-form-urlencoded` and `j_username` / `j_password` in the body
2. Successful login returns the session in the `JSESSIONID` cookie
3. GET `/dataservice/client/token` returns an X-XSRF token
4. Later requests carry the `JSESSIONID` cookie / requests that change data, such as POST, also need the `X-XSRF-TOKEN` header
```http
POST https://<sd-wan-manager>/j_security_check
Content-Type: application/x-www-form-urlencoded

j_username=<username>&j_password=<password>
```

GET `/dataservice/device` lists the fabric devices / the device list is the array under `"data"`
```json
{
  "data": [
    {
      "system-ip": "10.255.0.11",
      "host-name": "BR1-EDGE1",
      "device-type": "vedge",
      "reachability": "reachable",
      "status": "normal",
      "site-id": "100"
    }
  ]
}
```

**Policy**
Configured on SD-WAN Manager

| Policy                     | Enforced on                                | Examples                                                              |
| -------------------------- | ------------------------------------------ | --------------------------------------------------------------------- |
| Centralized control policy | SD-WAN Controllers, on OMP routes          | Topology (hub-and-spoke, regional mesh), VPN membership               |
| Centralized data policy    | Edge devices, held in memory not in config | AAR, traffic data (filtering, next-hop change, service chaining, NAT) |
| Localized policy           | Edge devices                               | ACLs, QoS, local routing policy (OSPF/BGP route policy)               |

### SD-WAN Controller
Control plane of the architecture
- formerly vSmart
- Only available as VMs

**Overlay Management Protocol (OMP)**
Proprietary routing protocol that distributes overlay reachability
- Runs inside the DTLS/TLS control connection between each edge device and SD-WAN Controller
- Hub and Spoke Topology: Edge devices peer only with SD-WAN Controllers
- Advertises three route types along with encryption keys and policy:
	- OMP routes (vRoutes): service-side prefixes an edge learns locally (connected, static, OSPF, BGP) and redistributes into OMP
	- TLOC routes: identify a WAN attachment point on an edge device by System IP, color, and encapsulation / serve as next hops for OMP routes
		- Color marks the transport as private (private addresses) or public (public addresses)
	- Service routes: network services (firewall, IPS, load balancer) attached at a site advertised per VPN
- Segmentation: each service VPN is a separate routing table on the edge / OMP carries each route's VPN so remote edges forward traffic into the same VPN
- Centralized policy is applied to OMP advertisements before they reach the edge devices, so filtering or modifying them changes the fabric topology itself
- Edge devices then build IPsec tunnels directly to each other, between TLOCs
	- Full-Mesh topology
	- Hub-and-spoke / partial mesh: Full-Mesh sessions can overload small branch routers 

### SD-WAN Validator
Orchestration plane of the architecture / authenticates SD-WAN Controllers and vEdge routers and coordinates connectivity
- formerly vBond
- SD-WAN Manager and SD-WAN Controllers are configured with the Validator's address and keep a permanent connection to it
- Requires public IP address that all devices can connect to
- Detects edge devices behind NAT using STUN and tells peers their public address and port
	- direct tunnel fails when both sites sit behind symmetric NAT
- Available as hardware or VMs

**Allow list**
edge serial numbers registered in Cisco PnP Connect synced to SD-WAN Manager pushed to the Validator and SD-WAN Controllers

**Edge onboarding**
1. learns the Validator's address from bootstrap config or PnP (zero-touch)
2. transient DTLS connection admitted only if its certificate serial is on the allow list and its organization name matches
3. receives SD-WAN Manager and SD-WAN Controller addresses
4. builds control connections to SD-WAN Manager and SD-WAN Controllers / each mutually authenticates and repeats the checks
5. drops the Validator connection

### vEdge
Data plane of the architecture / Software or hardware routers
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

### Application-Aware Routing (AAR)
Centralized data plane policy that steers each application onto a tunnel meeting its SLA
- BFD probes inside every tunnel measure liveness plus loss, latency, and jitter
- Protects applications during brownouts and soft failures that routing protocols cannot see

### Cloud OnRamp
Extends SD-WAN path selection and the overlay to cloud services
- SaaS: Edge devices probe each SaaS application over every Internet exit for path with lowest loss and latency / probes replace BFD
- IaaS: Virtual edge routers in the public cloud join the overlay / segmentation and policy extend into cloud networks
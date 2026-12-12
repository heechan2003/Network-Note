---
type: concept
domain: networking
status: draft
aliases:
  - SD-Access
  - Software-Defined Access
  - Cisco SD-Access
sources:
  - https://www.cisco.com/c/en/us/td/docs/solutions/CVD/Campus/cisco-sda-design-guide.html
---

# Software-Defined Access (SD-Access)
LAN Architecture / Cisco defined solution for automating campus LANs
- Policy decoupled from topology: group identity rather than subnet/VLAN/Address
- Centralized automation and assurance
![[Software-Defined Access (SD-Access)-img-20260922-164423.png]]
![[Software-Defined Access (SD-Access)-img-20261001-225436.png]]

## Segmentation
Controls which endpoints may communicate across the fabric
- Policy is tied to endpoint identity (VN and SGT carried in VXLAN)

### Virtual Network (VN)
Macro Segmentation [[Networking/Layer 3/Virtual Routing and Forwarding (VRF)|VRF]] on every fabric node allowing complete Layer 3 isolation 
- Separate routing table per VN / No traffic between VNs inside the fabric
- Control plane keeps VNs separated with the LISP Instance ID
- Data plane keeps VNs separated with the VXLAN VNI
- Host pool: IP subnet assigned to a VN / every edge node gets an SVI for it

**Anycast Gateway**
Same SVI IP and MAC address on every edge node
- No FHRP needed: every edge node is the gateway
- Endpoint keeps its IP address and gateway when it moves to another edge node / subnet is stretched across the fabric

### Scalable Group
Micro segmentation controlling which groups talk inside a VN / Group-to-group permit or deny within VN
- [[Cisco TrustSec]]: Edge nodes classify endpoints into groups as they connect
- Group policy is defined in Catalyst Center
- Edge nodes enforce group policy for traffic to their attached endpoints

## Fabric
Combination of the [[Networking/Virtualization/Overlay Networking|overlay and the underlay]]
![[Attachments/Networking/SD-Access/Exported image 20260724140832-7.png|Fabric VXLAN Tunnel]]

### Nodes

| Node Type          | Role                                                                                                                                                 |
| ------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| Edge node          | Access switch for endpoints / LISP xTR / anycast gateway Authenticates endpoints, assigns VN and SGT, registers them with the control plane node     |
| Control plane node | LISP Map Server/Map Resolver (MS/MR) / host tracking database mapping each endpoint to the node it sits behind                                       |
| Border node        | LISP proxy xTR connecting the fabric to outside networks / translates VN and SGT at the handoff                                                      |
| Intermediate node  | no fabric role Underlay-only router or switch between fabric nodes / forwards VXLAN as plain IP                                                      |
| Extended node      | Layer 2 switch below an edge node that extends fabric VLANs into non-carpeted areas such as factories / policy extended nodes add SGT enforcement    |
| Fabric WLC         | Registers wireless clients with the control plane node (LISP) / client data travels in VXLAN from fabric APs to the edge node, not CAPWAP to the WLC |
- Fabric in a Box: border, control plane, and edge roles on one device for small sites
- Catalyst Center (automation, assurance) and ISE (identity, SGT policy) sit outside the fabric as the management layer
- Catalyst Center outage: user traffic is unaffected, but Assurance stops collecting data and no changes can be provisioned
 
### SD-Access Underlay
Provides IP connectivity between fabric nodes
- Underlay routes are fabric node loopbacks, which serve as RLOCs
- Recommended design is Layer 3 routed access with IS-IS / Layer 2 underlay with STP is possible but not recommended
- MTU: VXLAN adds 50 bytes of overhead and sets the DF bit so the underlay must carry frames larger than 1500 bytes / Cisco recommends 9100-byte MTU

**Underlay Models**
- Manual underlay: configured by CLI or API / allows custom designs such as OSPF and running the fabric over an existing network
- Automated underlay: Catalyst Center LAN Automation provisions it through Plug and Play
    - All switches are layer 3, uses IS-IS as routing protocol
    - Edge nodes acts as default gateway of end hosts (routed access layer)
![[Attachments/Networking/SD-Access/Exported image 20260724140826-3.png|SDAccess Underlay ISIS ISIS ISIS ISIS ISIS All lay...]]

### SD-Access Overlay
Fully automated by Catalyst Center in either underlay model

| Plane   | Technology                                                                | Function                                                                                         |
| ------- | ------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| Control | [[Networking/Virtualization/Locator ID Separation Protocol (LISP)\|LISP]] | Maps each endpoint (EID) to the fabric node it sits behind (RLOC)                                |
| Data    | [[Networking/Virtualization/Virtual Extensible LAN (VXLAN)\|VXLAN]]-GPO   | Encapsulates the original Ethernet frame between fabric nodes / carries VN and SGT in the header |
| Policy  | [[Cybersecurity/Identity and Access/Cisco TrustSec\|Cisco TrustSec]]      | Assigns each endpoint a Scalable Group Tag (SGT) / policy follows the group, not the IP address  |

**VXLAN-GPO (Group Policy Option)**
Cisco extension of the VXLAN header for SD-Access
- VNI: 
	- Layer 2 VNI identifies the host pool's VLAN (broadcast domain)
	- Layer 3 VNI identifies the VN (VRF, = LISP Instance ID)
- Group Policy ID: 16-bit field carrying the source SGT
- G bit: set when an SGT is present
- A bit: set once policy has been applied so later devices skip it

**Operation**
![[Attachments/Networking/SD-Access/Exported image 20260724140828-4.png|PC2 is reachable via SW2. PC1 SW1 SW2 PC2 SW3 Cont...]]
SW2 tells SW3 (Control Node) that PC 2 is reachable

![[Attachments/Networking/SD-Access/Exported image 20260724140829-5.png|Dst PC2 PC2 is reachable via SW2. PC1 SW1 SW2 PC2 ...]]
The control node returns the endpoint-to-edge mapping to SW1 / it does not communicate directly with PC1

![[Attachments/Networking/SD-Access/Exported image 20260724140830-6.png|Dst PC2 VXLAN Tunnel PC1 SW1 SW2 PC2 SW3 Control n...]]
VXLAN tunnel built between SW1 and SW2

## Traditional Network Interoperability
Fabric reaches any non-fabric network (including the traditional campus) only through border nodes
![[Software-Defined Access (SD-Access)-img-20261001-225815.png]]

### Border Node Types

| Type                           | Connects to                                  | Routing logic                                                                      |
| ------------------------------ | -------------------------------------------- | ---------------------------------------------------------------------------------- |
| Internal (rest of company)     | Known networks: data center, shared services | Registers the external prefixes with the control plane node                        |
| External / Default (outside)   | Unknown networks: internet, WAN              | Gateway of last resort / prefixes not registered, edges use it as the default exit |
| Internal + external / Anywhere | Both                                         | Registers known prefixes and acts as the default exit                              |

### Layer 3 Handoff
IP-based transit: border hands each VN to the upstream or fusion device with VRF-lite and BGP
1. Border removes the VXLAN encapsulation / traffic continues as native IP
2. Each VN leaves the border as a separate VRF
3. SGTs are lost in the IP handoff
	- SXP or inline-tagging carries them to TrustSec-aware devices

SD-Access transit: connects fabric sites while keeping VXLAN encapsulation
- VN and SGT stay in the VXLAN header: segmentation is preserved across sites
- Requires transit control plane node and MTU-capable IP network between sites

**Fusion Device**
Router, Layer 3 switch, or firewall outside the border that leaks routes between VNs
- VNs are fully isolated inside the fabric, so shared services (DHCP, DNS, ISE, Catalyst Center) are reached through route leaking here

### Layer 2 Handoff
Layer 2 border bridges a fabric segment to a traditional VLAN in the same subnet
- Endpoints keep their IP addresses while they migrate into the fabric
- Layer 2 border becomes the default gateway for the traditional VLAN / any traditional SVI with the same IP address must be disabled
- Layer 2 border inherits the traditional network's STP, loop, and broadcast-storm problems / Cisco recommends dedicating a device to this role

### Migration
Migrate traditional campus to SD-Access

**Parallel**
- build the fabric next to the existing network then re-patch switches over

**Incremental**
- Pick existing switches (often core or distribution layer) and convert them to border/control plane nodes
- convert existing switches to edge nodes in place
- Layer 2 handoff bridges the rest

**Hybrid**
- New core switches as border and control nodes
- access switches converted incrementally

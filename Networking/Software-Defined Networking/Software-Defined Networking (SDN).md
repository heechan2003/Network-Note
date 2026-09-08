---
type: concept
domain: networking
status: reviewed
aliases:
  - Software Defined Network
  - SDN
sources:
  - https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-2-x/user-guide/cisco-catalyst-center-user-guide-3-2-x/b_cisco_catalyst_center_ug_3_1_x_chapter_01110.html
---

# Software-Defined Networking (SDN)
## Network Planes
![[Attachments/Networking/Software-Defined Networking (SDN)/Exported image 20260724140818-0.png|R1 R2 Management Management Plane Plane Configurat...]]

### Data Plane / Forwarding Plane
All tasks involved in forwarding user data/traffic from one interface to another
- Router/Switch forwarding
- Encapsulation/De-encapsulation
- Denying/Dropping packets
 
### Control Plane
Functions that learn topology and reachability, run control protocols, and
program forwarding state.
- Examples include routing protocols, ARP/ND processing, and spanning tree
- General-purpose CPUs normally run control protocols, while forwarding ASICs
  apply the programmed result at line rate
- Exact-match Layer 2 MAC tables are commonly implemented with CAM or hash
  tables. TCAM supports ternary matches and is commonly used for ACLs and
  prefix/policy lookups; implementation varies by platform.
 
### Management Plane
Performs Overhead work / Consists of protocols that are used to manage devices
- SSH/Telnet, Syslog, SNMP, NTP
- Usually managed by CPU
 
## Software-Defined Networking
Also called Software Defined Architecture or Controller-based Networking

![[Attachments/Networking/Software-Defined Networking (SDN)/Exported image 20260724140823-1.png|Application Layer App Contains scriptsapplications...]]

Networking that makes network behavior programmable and separates parts of
control from packet forwarding. A controller is normally *logically*
centralized, but it can be physically distributed and devices can retain local
control-plane functions.
- Calculating routes
- Interact programmatically with the network devices using API (Application Programming Interface)
- Centralized management point
- Disaggregation: Separates control-plane and data-plane functions to the
  extent defined by the architecture
 
## SBI (Southbound Interface)
Used for communication between the controller and the network devices it controls gathering information of
- Devices in the network, topology, available interfaces in each devices, configurations
- Consists of communication protocol and API (facilitate data exchanges between programs)
- Examples include OpenFlow, NETCONF/YANG, RESTCONF, gNMI, P4Runtime, and
  vendor-specific APIs; support depends on the controller and device
 
## NBI (Northbound Interface)
Allows users to interact with the controller, access the data it gathers
 
## SD-Access
Cisco SDN solution for automating campus LANs

![[Attachments/Networking/Software-Defined Networking (SDN)/Exported image 20260724140825-2.png|Script App Direct via DNAC GUI REST API DNA Center...]]
- ACI (Application Centric Infrastructure): SDN solution for automating data center networks
- SD-WAN: SDN solution for automating WANs
- Cisco Catalyst Center (formerly Cisco DNA Center): Management and automation
  platform for SD-Access
 
### Switches
|Node Type|Role|
|---|---|
|Edge nodes|Connect end hosts|
|Border nodes|Connect devices outside of SD-Access domains, ie WAN routers|
|Control nodes|use LISP (Locator ID Separation Protocol) to perform various control plane functions|
 
### Underlay
Underlying physical network of devices and connections which provide IP connectivity
- Support VXLAN (Virtual Extensible LAN) tunnels of overlay
- Brownfield deployment: Introduces SD-Access into an existing network
- Greenfield deployment: Builds a new underlay provisioned by Catalyst Center
    - All switches are layer 3, uses IS-IS as routing protocol
    - Links between switches are routed ports / no STP needed
    - Edge nodes acts as default gateway of end hosts (routed access layer)

![[Attachments/Networking/Software-Defined Networking (SDN)/Exported image 20260724140826-3.png|SDAccess Underlay ISIS ISIS ISIS ISIS ISIS All lay...]]

### Overlay
Virtual network built on top of the physical underlay network

LISP provides the control plane of SD-Access
- A list of mappings of EIDs (Endpoint Identifiers) to RLOCs (Routing Locators)
- EIDs identify end hosts connected to edge switches, RLOC identify the edge switch which can be used to reach end hosts
- Cisco TrustSec provides group-based segmentation and policy
- SD-Access uses VXLAN (Virtual Extensible LAN) for the fabric data plane

![[Attachments/Networking/Software-Defined Networking (SDN)/Exported image 20260724140828-4.png|PC2 is reachable via SW2. PC1 SW1 SW2 PC2 SW3 Cont...]]

SW2 tells SW3 (Control Node) that PC 2 is reachable

![[Attachments/Networking/Software-Defined Networking (SDN)/Exported image 20260724140829-5.png|Dst PC2 PC2 is reachable via SW2. PC1 SW1 SW2 PC2 ...]]

The control node returns the endpoint-to-edge mapping to SW1; it does not
communicate directly with PC1.

![[Attachments/Networking/Software-Defined Networking (SDN)/Exported image 20260724140830-6.png|Dst PC2 VXLAN Tunnel PC1 SW1 SW2 PC2 SW3 Control n...]]

VXLAN tunnel built between SW1 and SW2
 
### Fabric
Combination of the overlay and the underlay, physical and virtual network as a whole

![[Attachments/Networking/Software-Defined Networking (SDN)/Exported image 20260724140832-7.png|Fabric VXLAN Tunnel]]

### Cisco Catalyst Center
Available in supported appliance and virtual deployment forms; exact options
depend on the Catalyst Center release.
- SDN controller in SD-Access
- Network manager in a traditional network (non SD-Access)
- Southbound management supports protocols such as NETCONF and RESTCONF
- Intent workflows translate higher-level network and policy inputs into
  validated device configurations, subject to platform and feature support
    - Solutions to cumbersome ACLs / thousands of entries
 
**Differences with Traditional Network Management**

| **Traditional network management**                     | **Catalyst Center**                                                               |
| ------------------------------------------------------ | --------------------------------------------------------------------------------- |
| Configure one by one by SSH or console                 | Devices Centrally managed and monitored from GUI and other apps using REST API    |
| Devices manually configured before deployment          | Administrators express supported network intent through Catalyst Center workflows |
| Configurations/Policies are per-device                 | Software versions, Configurations/policies managed centrally in DNA cente         |
| Network deployments can require repetitive manual work | Supported deployments can be provisioned and checked centrally                    |

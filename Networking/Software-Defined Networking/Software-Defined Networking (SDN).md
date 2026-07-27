---
type: concept
domain: networking
status: imported
aliases:
  - Software Defined Network
  - SDN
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

Functions that build tables, controls what the data plane does

- Forwarding decisions / Routing Table, ARP table, MAC table (CAM table), STP, etc
- Usually managed by CPU / replaceable by
    - Specalized hardware ASIC (Application-Specific Integrated Circuit): Chips responsible for the switching logic
    - MAC address stored in memory called TCAM (Ternary Content-addressable memory)
    - ASIC feeds dest MAC-addr of frame to TCAM, which returns matching MAC addr table entry, forwarded to appropriate interface
 
### Management Plane

Performs Overhead work / Consists of protocols that are used to manage devices

- SSH/Telnet, Syslog, SNMP, NTP
- Usually managed by CPU
 
## Software-Defined Networking

Also called Software Defined Architecture or Controller-based Networking

![[Attachments/Networking/Software-Defined Networking (SDN)/Exported image 20260724140823-1.png|Application Layer App Contains scriptsapplications...]]

Networking that centralizes the control plane into an application called a controller

- Calculating routes
- Interact programmatically with the network devices using API (Application Programming Interface)
- Centralized management point
- Disaggeragation: Separates the Control plane and Data plane functions
 
## SBI (Southbound Interface)

Used for communication between the controller and the network devices it controls gathering information of

- Devices in the network, topology, available interfaces in each devices, configurations
- Consists of communication protocol and API (facilitate data exchanges between programs)
- Examples: OpenFlow, Cisco OpFlex Cisco OnePK, NETCONF
 
## NBI (Northbound Interface)

Allows users to interact with the controller, access the data it gathers
 
## SD-Access

Cisco SDN solution for automating campus LANs

![[Attachments/Networking/Software-Defined Networking (SDN)/Exported image 20260724140825-2.png|Script App Direct via DNAC GUI REST API DNA Center...]]

- ACI (Application Centric Infrastructure): SDN solution for automating data center networks
- SD-WAN: SDN solution for automating WANs
- Cisco DNA (Digital Network Architecture) Center: Controller at the center of SD-Access
 
### Switches

|   |   |
|---|---|
|Edge nodes|Connect end hosts|
|Border nodes|Connect devices outside of SD-Access domains, ie WAN routers|
|Control nodes|use LISP (Locator ID Separation Protocol) to perform various control plane functions|
 
### Underlay

Underlying physical network of devices and connections which provide IP connectivity

- Support VXLAN (Virtual Extensible LAN) tunnels of overlay
- Brownfield Deployment: SD-Access on top of an exsiting network
- Greenfield Deployment: New deployment configured by DNA center to use the optimal SD-Access underlay
    - All switches are layer 3, uses IS-IS as routing protocol
    - Links between switches are routed ports / no STP needed
    - Edge nodes acts as default gateway of end hosts (routed access layer)

![[Attachments/Networking/Software-Defined Networking (SDN)/Exported image 20260724140826-3.png|SDAccess Underlay ISIS ISIS ISIS ISIS ISIS All lay...]]

### Overlay

### Virtual network built on top of the physical underlay network

LISP provides the control plane of SD-Access

- A list of mappings of EIDs (Endpoint Identifiers) to RLOCs (Routing Locators)
- EIDs identify end hosts connected to edge switches, RLOC identify the edge switch which can be used to reach end hosts
- Cisco TrustSec (CTS) provides policy control (QoS, security policy, etc)
- SD-Access uses VXLAN (Vritual Extensible LAN) to build tunnels providing data plane

![[Attachments/Networking/Software-Defined Networking (SDN)/Exported image 20260724140828-4.png|PC2 is reachable via SW2. PC1 SW1 SW2 PC2 SW3 Cont...]]

SW2 tells SW3 (Control Node) that PC 2 is reachable

![[Attachments/Networking/Software-Defined Networking (SDN)/Exported image 20260724140829-5.png|Dst PC2 PC2 is reachable via SW2. PC1 SW1 SW2 PC2 ...]]

SW3 tells PC1 that PC2 is reachable via SW2

![[Attachments/Networking/Software-Defined Networking (SDN)/Exported image 20260724140830-6.png|Dst PC2 VXLAN Tunnel PC1 SW1 SW2 PC2 SW3 Control n...]]

VXLAN tunnel built between SW1 and SW2
 
### Fabric

### Combination of the overlay and the underlay, physical and virtual network as a whole

![[Attachments/Networking/Software-Defined Networking (SDN)/Exported image 20260724140832-7.png|Fabric VXLAN Tunnel]]

### Cisco DNA Center

Application installed on Cisco UCS (Unified Computing System) server hardware

- SDN controller in SD-Access
- Network manager in a traditional network (non SD-Access)
- SBI supports protocol such as NETCONF and RETCONF
- Enables Intent-Based Networking (IBN) allow engineer to communicate their intent for network behavior to DNA center / DNA center takes care of the details of the actual configurations and policies on the device
    - Solutions to cumbersome ACLs / thousands of entries
 
**Differences with Traditional Network Management**

|   |   |
|---|---|
|**TraditionalNetworkManagement**|**DNA Center**|
|Configure one by one by SSH or console|Devices Centrally managed and monitored from GUI and other apps using REST API|
|Devices manually configured before deployment|Admin communicates intended network behavior with DNA center for IBN|
|Configurations/Policies are per-device|Software versions, Configurations/policies managed centrally in DNA cente|
|Network deployments take long time|Network deployments quicker, automatically receive configurations from DNA center without manual configuration|

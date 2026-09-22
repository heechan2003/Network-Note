---
type: concept
domain: networking
status: reviewed
aliases:
  - Software Defined Network
  - SDN
---

# Software-Defined Networking (SDN)
## Controller-Based Networking
Also called Software Defined Architecture

![[Attachments/Networking/Software-Defined Networking (SDN)/Exported image 20260724140823-1.png|Application Layer App Contains scriptsapplications...]]
Networking that makes network behavior programmable and separates parts of
control from packet forwarding
- Controller is normally logically centralized, but can also be physically distributed and devices can retain local control-plane functions
- Calculating routes
- Interact programmatically with the network devices using API (Application Programming Interface)
- Centralized management point
- Disaggregation: Separates control-plane and data-plane functions to the extent defined by the architecture
 
## Southbound Interface (SBI)
Used for communication between the controller and the network devices it controls 

### Gathered Information
- Devices in the network, topology, available interfaces in each devices, configurations
- Consists of communication protocol and API (facilitate data exchanges between programs)
- Examples include OpenFlow, NETCONF/YANG, RESTCONF, gNMI, P4Runtime, and vendor-specific APIs
 
## Northbound Interface (NBI)
Allows users to interact with the controller, access the data it gathers
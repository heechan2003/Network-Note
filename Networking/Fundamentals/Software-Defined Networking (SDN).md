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
- Consists of communication protocol and API: facilitate data exchanges between programs
- Gathered Information: Devices in the network, topology, available interfaces in each devices, configurations
- Examples include OpenFlow, NETCONF/YANG, RESTCONF, gNMI, P4Runtime, and vendor-specific APIs

## Northbound Interface (NBI)
Used to access the SDN controller itself
- Connected through GUI or API
- Used to automate network administration such as
	- List information from all network devices
	- Show status of all physical interfaces in the network
	- Add new VLAN on all switches
	- Show topology of entire network
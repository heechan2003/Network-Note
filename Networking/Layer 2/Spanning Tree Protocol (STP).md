---
type: concept
domain: networking
status: imported
aliases:
  - STP
  - Spanning Tree Protocol
---

# Spanning Tree Protocol (STP)

IEEE 802.1D.  
Prevents Layer 2 loops by placing redundant ports in a blocking state, disabling the interface
 
## Versions

**IEEE**

|   |   |
|---|---|
|STP (802.1D)|Original STP, All VLANs share one STP instance / can't load balance|
|Rapid STP (802.1w)|Much faster converging/adapting / can't load balance|
|Multiple STP (802.1s)|Modified RSTP mechanics / group multiple VLANs into different instances to perform load balancing (e.g. VLAN 1-5 \> instance 1, VLAN 6-10 \> instance 2)￼**Standard for larger networks**|
 
**Cisco**

|   |   |
|---|---|
|PVST+ (Per-VLAN spanning Tree Plus)|Upgrade to 802.1D, VLAN has its own STP instance / Load Balance|
|Rapid PVST+|Upgrade to 802.1W / load balance￼**Standard for medium to small networks**|
 
## STP Port States

|   |   |   |
|---|---|---|
|Forwarding|Stable|Root/Designated Ports￼Default, send and receive normal traffic, BPDUs  <br>Learns MAC address  <br>Receives BPDUs and direct them to system module  <br>Switched frames from other ports are advanced  <br>Receives and responds to network management messages|
|Blocking|Stable|Non-desginated Ports￼Act as backup, Enter forwarding state if an interface fails  <br>Receive STP BPDUs  <br>Does not forward STP BPDUs  <br>Does not learn MAC addresses|
|Listening|Transitional|Root/Designated Ports  <br>Enter listening state from blocking state  <br>15 seconds by deafult (determined by forward delay timer)  <br>Forwards / Receives STP BPDUs|
|Learning|Transitional|Root/Designated Ports￼Enter learning state from listening state￼15 seconds by default (determined by forward dealy timer)￼Sends / Receives STP BPDUs￼Learns MAC address|

![[Attachments/Networking/Spanning Tree Protocol (STP)/Exported image 20260724103659-0.png|STP Port State SendReceive Frame MAC address BPDUS...]]

- Forwarding interface can move directly to a blocking state / Blocking Interface can't move directly to forwarding state
 
## STP Timers

|   |   |   |
|---|---|---|
|Hello|Root Bridges sends Hello BPDUs, other switches send Hello BPDUs out of their designated ports|2 sec|
|Forward Delay|Time each switch stays in both listening and learning states|15 sec|
|Max Age|How long an interface will wait after ceasing to receive Hello BPDUs to change the STP topology￼Timer reset when Hello BPDU is received  <br>Max age timer reaching to 0 \> switch reevaluate STP choices (root bridge, local root, desginated and non-designated port)|20 sec|
 
## BPDU (Bridge Protocol Data Unit)

![[Attachments/Networking/Spanning Tree Protocol (STP)/Exported image 20260724103701-1.png|Frame 999 68 bytes on wire 544 bits, 68 bytes capt...]]  
![[Attachments/Networking/Spanning Tree Protocol (STP)/Exported image 20260724103703-2.png|Bridge ID Bridge Priority MAC Address 16 bits 48 b...]]  
![[Attachments/Networking/Spanning Tree Protocol (STP)/Exported image 20260724103704-3.png|Bridge Priority Extended System ID VLAN ID 2 1 409...]]

- Bridge Priority can only be changed in units of 4096
    - Default: 32768
- STP-enabled switches send/receive HelloBPDUs out of all interfaces, defaul timer is 2 seconds
- Switch receiving HelloBPDU on an interface knows that interface is connected to another switch
 
## Root Bridge

Switch assumes it is the root bridge / only gives up position when it receives superior BPDU (lower Bridge ID)

- Bridge ID field is used to elect a root bridge for the network / lowest Bridge ID = root bridge
- All ports on the root bridge are put in a forwarding state (designated ports), and other switches in topology must have a path to reach the root bridge
- Once the topology has converged, only the root bridge sends BPDU
 
## Root Cost

![[Attachments/Networking/Spanning Tree Protocol (STP)/Exported image 20260724103709-4.png|Speed STP Cost 10 Mbps 100 100 Mbps 19 1 Gbps 4 10...]]  
![[Attachments/Networking/Spanning Tree Protocol (STP)/Exported image 20260724103711-5.png|SW1 Cost 0 SW2 PC1 Cost 0 Cost 4 PC2 GO2 G00 G01 D...]]  

## STP Load Balancing

different interfaces and switches are used in different vlans on same LAN
 
## Process

1. The switch with lowest bridge ID is elected as the root bridge
2. Each remaining switch will select ONE of its interfaces to be its root port. Interface with the lowest root cost will be root port (forwarding state)￼Root Port Selection:
    1. Lowest Root Cost
    2. Lowest neighbor bridge ID
    3. Lowest neighbor port ID (Used when root cost tied, Port priority + port number)
3. Each remaining Collision Domain will select ONE interface to be a desginated port , the other port in the collision domain will be a non-designated (blocking)￼Designated Port Selection:
    1. Interface on switch with Lowest Root Cost
    2. Interface on switch with Lowest bridge ID

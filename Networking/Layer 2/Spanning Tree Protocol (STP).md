---
type: concept
domain: networking
status: reviewed
aliases:
  - STP
  - Spanning Tree Protocol
sources:
  - https://www.cisco.com/c/en/us/tech/lan-switching/spanning-tree-protocol/index.html
---

# Spanning Tree Protocol (STP)

Spanning Tree Protocol prevents Layer 2 forwarding loops by creating a
loop-free active topology and placing redundant paths in a non-forwarding
state. The interface remains operational for STP control traffic.
 
## Versions

**IEEE**

|   |   |
|---|---|
|STP (originally IEEE 802.1D)|Original spanning-tree operation, generally one common instance|
|RSTP (originally IEEE 802.1w)|Rapid convergence while retaining a single common instance|
|MSTP (originally IEEE 802.1s)|Maps multiple VLANs to independently calculated RSTP instances, allowing topology engineering and reducing instance count|
 
**Cisco**

|   |   |
|---|---|
|PVST+ (Per-VLAN Spanning Tree Plus)|Cisco implementation with an 802.1D-style instance per VLAN|
|Rapid PVST+|Cisco implementation with an RSTP-style instance per VLAN|

The original amendments have been incorporated into the maintained IEEE
802.1Q standard. Choice among MSTP, Rapid PVST+, and other implementations is a
design and interoperability decision, not a fixed network-size rule.
 
## STP Port States

|   |   |   |
|---|---|---|
|Forwarding|Stable|Root/designated ports forward user frames, learn source MAC addresses, and process BPDUs|
|Blocking|Stable|Non-designated ports receive BPDUs but do not forward user frames or learn source MAC addresses|
|Listening|Transitional|Participates in STP but does not learn or forward user frames; 15 seconds with default forward delay|
|Learning|Transitional|Learns source MAC addresses but does not yet forward user frames; 15 seconds with default forward delay|

![[Attachments/Networking/Spanning Tree Protocol (STP)/Exported image 20260724103659-0.png|STP Port State SendReceive Frame MAC address BPDUS...]]

- Forwarding interface can move directly to a blocking state / Blocking Interface can't move directly to forwarding state
 
## STP Timers

|   |   |   |
|---|---|---|
|Hello|The root originates configuration information; designated bridges transmit updated configuration BPDUs|2 sec|
|Forward Delay|Time each switch stays in both listening and learning states|15 sec|
|Max Age|How long stored configuration-BPDU information remains valid without being refreshed; expiration causes STP to reevaluate the topology|20 sec|
 
## BPDU (Bridge Protocol Data Unit)

![[Attachments/Networking/Spanning Tree Protocol (STP)/Exported image 20260724103701-1.png|Frame 999 68 bytes on wire 544 bits, 68 bytes capt...]]  
![[Attachments/Networking/Spanning Tree Protocol (STP)/Exported image 20260724103703-2.png|Bridge ID Bridge Priority MAC Address 16 bits 48 b...]]  
![[Attachments/Networking/Spanning Tree Protocol (STP)/Exported image 20260724103704-3.png|Bridge Priority Extended System ID VLAN ID 2 1 409...]]

- Bridge Priority can only be changed in units of 4096
    - Default: 32768
- STP-enabled switches process BPDUs on participating interfaces; the default
  hello time is 2 seconds
- Switch receiving HelloBPDU on an interface knows that interface is connected to another switch
 
## Root Bridge

Switch assumes it is the root bridge / only gives up position when it receives superior BPDU (lower Bridge ID)

- Bridge ID field is used to elect a root bridge for the network / lowest Bridge ID = root bridge
- All ports on the root bridge are put in a forwarding state (designated ports), and other switches in topology must have a path to reach the root bridge
- Once converged, the root originates the root information and downstream
  designated bridges transmit their own updated configuration BPDUs
 
## Root Cost

![[Attachments/Networking/Spanning Tree Protocol (STP)/Exported image 20260724103709-4.png|Speed STP Cost 10 Mbps 100 100 Mbps 19 1 Gbps 4 10...]]  
![[Attachments/Networking/Spanning Tree Protocol (STP)/Exported image 20260724103711-5.png|SW1 Cost 0 SW2 PC1 Cost 0 Cost 4 PC2 GO2 G00 G01 D...]]  

## STP Load Balancing

Per-VLAN or multiple-instance implementations can select different active paths
for different VLANs.
 
## Process

1. The switch with lowest bridge ID is elected as the root bridge
2. Each non-root switch selects one root port. Root-port selection compares:
    1. Lowest Root Cost
    2. Lowest neighbor bridge ID
    3. Lowest sender port ID
    4. Lowest local receiver port ID
3. Each Layer 2 segment selects one designated port; other redundant ports on
   that segment become non-designated. Designated-port selection compares:
    1. Interface on switch with Lowest Root Cost
    2. Interface on switch with Lowest bridge ID
    3. Lowest sender port ID

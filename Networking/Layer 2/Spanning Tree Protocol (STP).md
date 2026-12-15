---
type: concept
domain: networking
status: reviewed
aliases:
  - STP
  - Spanning Tree Protocol
sources:
  - https://www.cisco.com/c/en/us/tech/lan-switching/spanning-tree-protocol/index.html
commands:
  - "[[Networking/Cisco IOS/Commands/STP (Cisco IOS)|STP (Cisco IOS)]]"
---

# Spanning Tree Protocol (STP)
Spanning Tree Protocol prevents Layer 2 forwarding loops by creating a loop-free active topology and placing redundant paths in a non-forwarding state
- interface remains operational for STP control traffic.

## Versions
**IEEE**

| IEEE Protocol                                                                             | Description                                                                                                               |
| ----------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| STP (originally IEEE 802.1D)                                                              | Original spanning-tree operation, generally one common instance                                                           |
| [[Networking/Layer 2/Rapid Spanning Tree Protocol (RSTP)\|RSTP]] (originally IEEE 802.1w) | Rapid convergence while retaining a single common instance                                                                |
| [[Networking/Layer 2/Multiple Spanning Tree (MST)\|MSTP]] (originally IEEE 802.1s)        | Maps multiple VLANs to independently calculated RSTP instances, allowing topology engineering and reducing instance count |
 
**Cisco**

| Cisco Protocol                      | Description                                                 |
| ----------------------------------- | ----------------------------------------------------------- |
| PVST+ (Per-VLAN Spanning Tree Plus) | Cisco implementation with an 802.1D-style instance per VLAN |
| Rapid PVST+                         | Cisco implementation with an RSTP-style instance per VLAN   |

## STP Port States
| Port State | Phase        | Behavior                                                                                                |
| ---------- | ------------ | ------------------------------------------------------------------------------------------------------- |
| Forwarding | Stable       | Root/designated ports forward user frames, learn source MAC addresses, and process BPDUs                |
| Blocking   | Stable       | Non-designated ports receive BPDUs but do not forward user frames or learn source MAC addresses         |
| Listening  | Transitional | Participates in STP but does not learn or forward user frames; 15 seconds with default forward delay    |
| Learning   | Transitional | Learns source MAC addresses but does not yet forward user frames; 15 seconds with default forward delay |
![[Attachments/Networking/Spanning Tree Protocol (STP)/Exported image 20260724103659-0.png|STP Port State SendReceive Frame MAC address BPDUS...]]
- Forwarding interface can move directly to a blocking state / Blocking Interface can't move directly to forwarding state

## STP Port Roles
| Port Role      | Definition                            |
| -------------- | ------------------------------------- |
| Root           | Shortest path toward root             |
| Designated     | Best port on each segment             |
| Non-Designated | Redundant path through another bridge |

## STP Timers
|Timer|Purpose|Default Value|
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
- STP-enabled switches process BPDUs on participating interfaces; the default hello time is 2 seconds
- Switch receiving HelloBPDU on an interface knows that interface is connected to another switch

**BPDU Destination MAC**
- IEEE STP, RSTP, MST: 0180.C200.0000
- Cisco PVST+, Rapid PVST+: 0100.0CCC.CCCD

**Port ID**
Port Priority + Port number (e.g. 128.3)
- Port-priority value 0 - 240 / increments of 16 / Default: 128
 
## Root Bridge
Switch assumes it is the root bridge / only gives up position when it receives superior BPDU (lower Bridge ID)
- Bridge ID field is used to elect a root bridge for the network / lowest Bridge ID = root bridge
- All ports on the root bridge are put in a forwarding state (designated ports), and other switches in topology must have a path to reach the root bridge
- Once converged, the root originates the root information and downstream designated bridges transmit their own updated configuration BPDUs
 
## Root Cost
Root advertises cost of 0
Path cost through port: receiving port's STP cost + root path cost carried in BPDU
![[Attachments/Networking/Spanning Tree Protocol (STP)/Exported image 20260724103711-5.png|SW1 Cost 0 SW2 PC1 Cost 0 Cost 4 PC2 GO2 G00 G01 D...]]
Each switch compares the root cost it advertises excluding the shared segment's own cost
- SW2 and SW3 both advertise 4 on their shared link (not 4 + 4)
- tie: lower bridge ID, so SW2 G0/0 is designated and SW3 G0/1 is blocked

### Short Path
|Speed|Short cost|
|---|--:|
|10 Mbps|100|
|100 Mbps|19|
|1 Gbps|4|
|10 Gbps|2
other STP models, old Catalyst default

### Long Path
| Speed    | Long cost |
| -------- | --------: |
| 10 Mbps  | 2,000,000 |
| 100 Mbps |   200,000 |
| 1 Gbps   |    20,000 |
| 10 Gbps  |     2,000 |
MST Default
 
## STP Process
1. Switches exchange and compare BPDUs. The switch with lowest bridge ID is elected as the root bridge
2. Each non-root switch selects one root port. Root-port selection compares:
    1. Lowest Root Cost (Cost to the root bridge)
    2. Lowest Sender bridge ID
    3. Lowest sender port ID
    4. Lowest local receiver port ID
3. Each Layer 2 segment selects one designated port. Designated-port selection compares:
    1. Interface on switch with Lowest Root Cost
    2. Interface on switch with Lowest bridge ID
    3. Lowest sender port ID
4. Ports that are neither root nor designated are redundant (Non-designated)
5. When a link fails or superior BPDU arrives, switches repeat the same comparisons and assign new port roles
	1. Transition: Listening > Learning > Forwarding

### Topology Change Notification (TCN)
Topology change occurs when non-PortFast port
- Enters forwarding state
- Leaves forwarding state

![[Spanning Tree Protocol (STP)-img-20260730-143128.png]]
![[Spanning Tree Protocol (STP)-img-20260730-145354.png]]
BPDU Type value indicate TCN BPDU
Flags value represent topology change (TC flag)

1. Topology changing switch (SW1, SW3) sends TCN BPDU through root port
2. Upstream designated switch (SW2, SW4) sets TCA (Topology Changing Acknowledgement) flag in next configuration BPDU, generates own TCN towards the root (SW3)
3. Root Bridge (SW3) configures BPDUs with TC flag throughout the topology
4. Receiving switches reduce MAC aging time to the forward-delay value (300 seconds to 15 seconds)

### TCN PortFast Relationship
Host ports should use PortFast because connecting/disconnecting endpoint does not create an alternative path through the switched network
- Without it, host-port transition cause unnecessary topology change and cause widespread MAC fast-aging
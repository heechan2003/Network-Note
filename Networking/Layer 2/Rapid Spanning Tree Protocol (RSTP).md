---
type: concept
domain: networking
status: reviewed
aliases:
  - RSTP
  - Rapid Spanning Tree
commands:
  - "[[Networking/Cisco IOS/Commands/STP (Cisco IOS)#Rapid PVST+|Rapid PVST+ (Cisco IOS)]]"
---

# Rapid Spanning Tree Protocol (RSTP)
Same purpose as [[Networking/Layer 2/Spanning Tree Protocol (STP)|STP]], elects root bridge, root ports, blocks specific ports with same rules as STP
- Compatible with STP / a Rapid PVST+ switch keeps its mode and falls back to legacy BPDUs only on the port facing a PVST+ switch / that link loses rapid convergence

## RSTP Port State
![[Attachments/Networking/Rapid Spanning Tree Protocol (RSTP)/Exported image 20260724103715-1.png|Frame STP Port State SendReceive forwarding MAC ad...]]
- Discarding: The port does not forward user traffic or learn MAC addresses. This state covers disabled ports and ports excluded from the active topology.
 
## RSTP Port Roles
Root port, Designated port roles doesn't change  
Non-designated port role divided into two
- Alternate port: Provides an alternate path toward the root bridge and receives superior information from another bridge
- Backup port: Provides a backup path to the same shared segment and receives superior information from another port on the same bridge; this role is rare on modern point-to-point switched links

![[Attachments/Networking/Rapid Spanning Tree Protocol (RSTP)/Exported image 20260724103717-2.png|SW1 Pri 32769 Mac a.a.a R Pri 32769 R D Pri 32769 ...]]
- On two ports from the same bridge attached to one shared segment, the lower port ID breaks the tie for designated-port selection
 
## RSTP BPDU
![[Rapid Spanning Tree Protocol (RSTP)-img-20260801-102209.png]]
- Classic 802.1D STP: The root originates configuration information / downstream designated bridges generate updated configuration BPDUs based on the superior information they received
- Rapid STP: ALL switches originate and send their own BPDUs from their designated port every 2 seconds
	- BPDU works as keep-alives, if switch misses 3 BPDUs assumes neighbor has failed
- BPDU Protocol version identifier: STP = 0 / RSTP = 2

## Link Types
|Link Type|Description|
|---|---|
|Edge|Port that is connected to an end host, moves directly to forwarding|
|Point-to-point|Direct connection between switches|
|Shared|Connection to a hub, half-duplex mode|
![[Attachments/Networking/Rapid Spanning Tree Protocol (RSTP)/Exported image 20260724103719-3.png|sw1 SW2 G11 GUL e p GOO e GO1 Pri 32769 Pri 32769 ...]]

## Process
Permission based forwarding, rather than timer-based forwarding
- Confirm that downstream switch confirmed that forwarding this link will not create a loop
![[Rapid Spanning Tree Protocol (RSTP)-img-20260801-115005.png]]

SW1-SW2 point-to-point link comes up
1. Both ports (SW1, SW2) initially remain in discarding
2. SW1 advertises the best BPDU and becomes designated bridge on the link
3. SW1 sends BPDU with Proposal bit set
4. SW2 receives the superior BPDU and selects that interface as its root port
5. Before accepting link, SW2 synchronizes/blocks its other non-edge ports
6. SW2 sends Agreement BPDU back
7. SW1-SW2 can move rapidly to forwarding

### Synchronization
Each link negotiates locally / Switch ensures other non-edge ports are currently safe before accepting new root path

**Ports considered safe**
- Ports in discarding
- Alternate Ports
- Backup Ports
- Edge Ports
- Ports already synchronized

### Topology-Change
![[Rapid Spanning Tree Protocol (RSTP)-img-20260801-120837.png]]

Non-edge port moves to forwarding
1. Switch starts the topology-change timer, twice the Hello time
2. Flushes dynamically learned MAC addresses on relevant ports
3. Sends BPDUs with Topology Change Bit set (Flood to other switches)
4. Neighboring switches propagate the topology-change information
5. MAC tables are rapidly corrected throughout the network

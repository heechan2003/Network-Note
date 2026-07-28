---
type: concept
domain: networking
status: imported
aliases:
  - RSTP
  - Rapid Spanning Tree
---

# Rapid Spanning Tree Protocol (RSTP)

Same purpose as STP, elects root bridge, root ports, blocks specific ports with same rules as STP.
 ![[Attachments/Networking/Rapid Spanning Tree Protocol (RSTP)/Exported image 20260724103714-0.png|Speed STP Cost RSTP Cost 10 Mbps 100 2,000,000 100...]]  

## Port State

![[Attachments/Networking/Rapid Spanning Tree Protocol (RSTP)/Exported image 20260724103715-1.png|Frame STP Port State SendReceive forwarding MAC ad...]]

- Discarding: The port does not forward user traffic or learn MAC addresses.
  This state covers disabled ports and ports excluded from the active topology.
 
## Port Roles

Root port, Designated port roles doesn't change  
Non-designated port role divided into two

- Alternate port: Provides an alternate path toward the root bridge and receives
  superior information from another bridge
- Backup port: Provides a backup path to the same shared segment and receives
  superior information from another port on the same bridge; this role is rare
  on modern point-to-point switched links

![[Attachments/Networking/Rapid Spanning Tree Protocol (RSTP)/Exported image 20260724103717-2.png|SW1 Pri 32769 Mac a.a.a R Pri 32769 R D Pri 32769 ...]]  

- On two ports from the same bridge attached to one shared segment, the lower
  port ID breaks the tie for designated-port selection
 
## BPDU

- BPDU flags different
- Classic 802.1D STP: The root originates configuration information; downstream
  designated bridges generate updated configuration BPDUs based on the
  superior information they received
- STP BPDU protocol version identifier: 0
- Rapid STP: ALL switches originate and send their own BPDUs from their designated port
- RSTP BPDU protocol version identifier: 2
 
## Link Types

|   |   |
|---|---|
|Edge|Port that is connected to an end host, moves directly to forwarding|
|Point-to-point|Direct connection between switches|
|Shared|Connection to a hub, half-duplex mode|

![[Attachments/Networking/Rapid Spanning Tree Protocol (RSTP)/Exported image 20260724103719-3.png|sw1 SW2 G11 GUL e p GOO e GO1 Pri 32769 Pri 32769 ...]]  

## Process

All switches running RSTP send BPDUs on designated ports each hello interval
(2 seconds by default). With default timers, loss of three consecutive BPDUs
can age neighbor information in about 6 seconds; explicit link failure can be
detected faster.

- Flush MAC addresses

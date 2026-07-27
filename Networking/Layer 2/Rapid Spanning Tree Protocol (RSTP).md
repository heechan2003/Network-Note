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

- Discarding State: Port administratively disabled, port is enabled but blocking traffic to prevent layer 2 loops
 
## Port Roles

Root port, Designated port roles doesn't change  
Non-designated port role divided into two

- Alternate Port: Discarding port that receives superior BPDU from another switch
    - Backup to the root port, switch immediately move its best alternate port to root
- Backup Port: Discarding port that receives a superior BPDU from another interface on the same switch / Hubs are not used in modern networks

![[Attachments/Networking/Rapid Spanning Tree Protocol (RSTP)/Exported image 20260724103717-2.png|SW1 Pri 32769 Mac a.a.a R Pri 32769 R D Pri 32769 ...]]  

- Interface with the lowest port ID will be selected as the designated port, other will be backup port
 
## BPDU

- BPDU flags different
- Classic STP: only root bridge originate BPDU, others just forwarded BPDUs they received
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

All switches running RSTP send their own BPDUs evey hello time (2sec)  
Switches age the BPDU information more quickly, Neghibor is lost if it misses 3 BPDUs (6sec)

- Flush MAC addresses

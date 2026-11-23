---
type: reference
domain: networking
status: reviewed
commands:
  - "[[Networking/Cisco IOS/Commands/STP (Cisco IOS)#PortFast|STP toolkit (Cisco IOS)]]"
---

# STP Toolkit (STP Optional Features)
Optional features that protect or speed up [[Networking/Layer 2/Spanning Tree Protocol (STP)|STP]] at the edge and on uplinks

## PortFast
Allows an edge-facing port to move immediately to forwarding, skipping the classic listening and learning delay
* Switch never generate a topology change notification
- It is not enabled on every access port by default unless a global default is  configured
- Configure it only on ports known to face end stations; trunk PortFast is  appropriate only for host-facing trunks such as some hypervisor links
- A PortFast port still participates in STP and sends BPDUs

## BPDU Guard
Places a protected PortFast port in the err-disabled state when it receives a BPDU
- Global default: protect ports while they are operational PortFast edge
- Interface: BPDU Guard unconditionally

### Problem
![[Attachments/Networking/STP Toolkit/Exported image 20260724103722-0.png|SW1 BPDU SW2 GO1 GO2 D D SW1config interface g01 B...]]
- Without BPDU Guard, a PortFast port receiving a BPDU can influence the topology and create a transient or persistent loop risk
- If SW2 has lower bridge priority, SW2 becomes root bridge / affects STP Topology
 
### ErrDisable
Cisco switch feature that disables a port under certain conditions (BPDU guard violation)

![[Attachments/Networking/STP Toolkit/Exported image 20260724103726-1.png|SW1 SW2 D R D Wall jack D R IN BPDU Bobs switch Bo...]]
- [[Networking/Cisco IOS/Commands/Errdisable Recovery (Cisco IOS)|ErrDisable Recovery]]: Re-enables err-disabled ports after certain period of time (300 seconds default). Recovery disabled by default.
 
## BPDU Filter
Suppresses BPDU transmission and/or reception according to how it is applied
Interface-level BPDU filtering is hazardous because it can hide a Layer 2 loop.

### Problem
![[Attachments/Networking/STP Toolkit/Exported image 20260724103728-2.png|SW1 SW2 D R D Wall jack D R IN BPDU D Bob from Acc...]]
- Switch port connected to an end host continues sending BPDU every 2 seconds
    - Sending BPDU uses some bandwidth and processing power on the switch
    - BPDUs contain information about LAN's STP Topology (security)
 
### Scenarios
BPDU filter enabled in global config mode and receives BPDU
1. BPDU filter disabled
2. PortFast and BPDU filter is disabled, the port acts as regular STP port
 
BPDU filter enabled in interface config mode and receives BPDU
- BPDU will be ignored
- BPDU Guard will not be triggered
 
## Root Guard
If a designated port receives a superior BPDU, Root Guard places the affected STP instance on that port in a root-inconsistent state instead of allowing the port to become a root port
* Prevent Designated ports from becoming root ports

### Problem
SW3 as the root bridge
![[Attachments/Networking/STP Toolkit/Exported image 20260724103729-3.png|SW1 SW2 D N R R D D possible congestion SW3]]

Customer's LAN connected to Service Provider's LAN (SW6 as the Root Bridge)
![[Attachments/Networking/STP Toolkit/Exported image 20260724103730-4.png|Service Provider Customer SW1 SW2 SW4 SW6 R D R D ...]]

### Root Guard Solution
- Root Guard blocks data for the affected VLAN or instance while superior BPDUs continue
- Recovery is automatic after superior BPDUs stop; the downstream bridge's numeric priority can be raised if it must remain less preferred

## EtherChannel Misconfiguration Guard
member ports are err-disabled with `channel-misconfig` to prevent a loop if BPDUs arrive on a channel from multiple source MACs
- neighbor has not bundled the links
- Enabled by default on Catalyst configured globally / not on the port-channel or member interfaces

## Unidirectional Link
Link where data transmission only occurs in one direction

### Problem
![[Attachments/Networking/STP Toolkit/Exported image 20260724103732-5.png|SW1 SW2]]
- Damaged cables
- Faulty connectors or transceivers (e.g. SFP modules)
- Common with Fiber-optic cables
    - Fiber-optic cables typically use two separate fibers
    - A transmitter, receiver, or fiber failure can create a unidirectional condition

 ![[Attachments/Networking/STP Toolkit/Exported image 20260724103733-6.png|SW1 SW2 D R 1 G01 D D D Unidirectional link! R GO1...]]
In classic STP, designated bridges transmit configuration BPDUs derived from the root information they receive.
1. SW3 G0/1 is a non-designated blocking port because it receives superior BPDUs from SW2
    1. SW2 has a superior bridge ID
2. SW2-SW3 link becomes unidirectional
    1. SW3 G0/1 will become a designated port as well, forwards BPDUs
3. SW2 ignores SW3's inferior BPDU, loop is created

### Loop Guard
Prevents a root or alternate port from becoming designated solely because BPDUs stopped arriving. Affected STP instance enters loop-inconsistent state the physical interface is not necessarily administratively disabled.
 
1. If expected BPDUs stop, a loop-guard-enabled root or alternate port enters loop-inconsistent state instead of becoming designated
2. The STP instance automatically recovers when valid BPDUs resume

Enable globally on all switches including the root bridge
- Loop Guard acts only on root and alternate ports, so it has no effect on designated ports
- Port roles change after a topology change, so a switch without protected ports today may have them later

### Unidirectional Link Detection (UDLD)
Verifies bidirectional neighbor communication
* Not part of STP toolkit but help prevent loops
* Often associated with fibre links
* Complementary with Loop Guard

![[STP Toolkit-img-20260801-175942.png]]
1. Each UDLD-enabled port periodically sends Layer 2 UDLD messages containing Device ID, Port ID, neighbor information, Message timing information
2. SW A can receive UDLD message but SW B can't. UDLD errdisable affected port

**Modes**
- Normal mode: disables link when unidirectionality is explicitly detected, if the neighbor just stops responding (B can't detect A), the port still stays up
- Aggressive mode: retries when stablished neighbor disappears, then err-disable

## UplinkFast
![[STP Toolkit-img-20260801-112512.png]]

Handles direct failure of switch's root port in classic STP
When the root port fails, UplinkFast:
1. Immediately selects blocked backup port
2. Moves directly to forwarding
3. Skips normal listening, learning delays
4. Sends special frames to upstream switches relearn where access switch's MAC addresses are located

## BackboneFast
![[STP Toolkit-img-20260801-111258.png]]

Helps STP recover faster when link fails somewhere else in the network
1. A switch receives an inferior BPDU from previous designated switch
2. Understands that neighbor probably lost path to root bridge
3. Instead of waiting for Max Age, immediately checks whether root is still reachable using Root Link Query message
4. Once verified remove stale STP information early
5. STP can recalculate topology sooner

## RSTP Toolkit
UplinkFast and BackboneFast are legacy Cisco 802.1D convergence enhancements whose functions are incorporated into RSTP (Not separate toolkits)
PortFast remains the Cisco term for an edge-port behavior and is used with both classic and rapid spanning tree



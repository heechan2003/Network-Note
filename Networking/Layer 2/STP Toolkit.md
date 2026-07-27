---
type: reference
domain: networking
status: imported
---

# STP Toolkit (STP Optional Features)

## PortFast

Allows a port to move immediately to the forwarding state, skipping listening and learning

- enabled on access ports connected to end hosts by default
- Portfast configured on a port immediately enters forwarding state when connected to another device
- Type Edge and Network / Edge is default
- Trunk port portfast for VMs and ROAS (Route on a stick)
- Still sends BPDUs on portfast enabled ports
- BPDU received on portfast port \> reverts back to regular STP port
 
## BPDU Guard

Err-Disable interface on portfast-enabled port if not an end host
 
### Problem

![[Attachments/Networking/STP Toolkit/Exported image 20260724103722-0.png|SW1 BPDU SW2 GO1 GO2 D D SW1config interface g01 B...]]

- If a PortFast-enabled port receives a STP BPDU, it will revert to acting like a STP port without portfast
- If SW2 has lower bridge priority, SW2 becomes root bridge / affects STP Topology
 
### ErrDisable

Cisco switch feature that disables a port under certain conditions (BPDU guard violation)

![[Attachments/Networking/STP Toolkit/Exported image 20260724103726-1.png|SW1 SW2 D R D Wall jack D R IN BPDU Bobs switch Bo...]]

- ErrDisable Recovery: Re-enables err-disabled ports after certain period of time (300 seconds default). Recovery disabled by default.
 
## BPDU Filter

Prevents a portfast port from sending BPDUs or process received BPDUs
 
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

Even if it receives a superior BPDU (lower Bridge ID), the switch will not accept the new switch as the root bridge / interface will enter broken state  
Prevent Designated ports from becoming root ports
 
### Problem

SW3 as the root bridge

![[Attachments/Networking/STP Toolkit/Exported image 20260724103729-3.png|SW1 SW2 D N R R D D possible congestion SW3]]  

Customer's LAN connected to Service Provider's LAN (SW6 as the Root Bridge)

![[Attachments/Networking/STP Toolkit/Exported image 20260724103730-4.png|Service Provider Customer SW1 SW2 SW4 SW6 R D R D ...]]

### Root Guard Solution

- Root Guard on SW2 Port and SW3 Port will cut off all traffic from Customer LAN￼Broken state (Root Inconsistent) ports
- Customer must increase SW6's bridge priority / Ports will be re-enabled / SW1 as root bridge
 
## Loop Guard

Prevent Non-designated or root ports from becoming designated ports / Interface will be disabled
 
### Unidirectional Link

Link where data transmission only occurs in one direction

![[Attachments/Networking/STP Toolkit/Exported image 20260724103732-5.png|SW1 SW2]]

- Damanged cables
- Faulty connectors or transceivers (e.g. SFP modules)
- Common with Fiber-optic cables
    - Fiber-optic cables typically use two separate fibers
    - Device fails to physical problem -\> unidirectional link
 ![[Attachments/Networking/STP Toolkit/Exported image 20260724103733-6.png|SW1 SW2 D R 1 G01 D D D Unidirectional link! R GO1...]]

BPDUs originate from the root bridge and are forwarded out of Designated ports
 
1. SW3 G0/1 is a Non-designated blocking port becasue it receives BPDUs from SW2
    1. SW2 has a superior bridge ID
2. SW2-SW3 link becomes unidirectional
    1. SW3 G0/1 will become a designated port as well, forwards BPDUs
3. SW2 ignores SW3's inferior BPDU, loop is created  
### Solution

1. Loop Guard-enabled port's Max Age Timer counts to 0, Non-desginated port enters Broken state instead of Designated port
2. If problem is resolved, Automatically re-enabled when BPDUs are received
   

## RSTP Toolkit

### UplinkFast / BackboneFast / Portfast

RSTP feature, built to allow ports to move directly to a forwarding state (in certain circumstances)

---
type: concept
domain: networking
status: imported
---

# Ethernet

A system connecting number of computer systems to form a local network, with protocols to control the passing of information and to avoid simultaneous transmission
 
## Ethernet Frame

![[Attachments/Networking/Ethernet/Exported image 20260724103611-0.png|Screenshot 20250806 at 9.26.02 PM.png]]

|   |   |   |
|---|---|---|
|Preamble|7 bytes|Allows devices to synchronize their receiver clock. Detect start of a frame.  <br>Sequence of 10101010|
|SFD (Strt Frame Delimeter)|1 byte|Marks the end of the preamble, beginning of rest of the frame  <br>10101011|
|Type / Length|2 bytes|Value of 1536 or greater indicates protocol type, length is determined via other methods  <br>Value of 1500 or less indicates LENGTH of the encapsulated packet<br><br>- IPv4: 0x8000<br>- IPv6: 0x86DD<br>- ARP: 0x0806<br>- TPID (802.1q tag): 0x8100|
|FCS (Frame Check Sequence)|4 bytes|Detects corrupted data, uses CRC (Cyclic Redundancy Check)|
 
Minimum size: 64bytes  
Header + trailer excluding (preamble, SFD): 18bytes  
Payload: 46bytes / Padding bytes are added if payload is less than 46bytes
 
## Ethernet Collision

### CSMA/CD (Carrier Sense Multiple Access with Collision Detection)

wired Ethernet (classic). Devices listen to collision domain until they detect that other devices are not sending Sends jamming signal to inform other devices in case of collision  
Waits random period before sending frames
 
### Late Collision

Collision that occurs after the first 512 bits (64bytes / slot time) of the frame have been transmitted

- full-duplex/half-duplex mismatch
- Exceeded Ethernet Cable length limits / Defective hardware
- Never occurs in properly designed Ethernet Network
 
### Taking turns

Take turns sending data on a shared channel

- Polling / Token passing
 
## Error Detection

|   |   |
|---|---|
|Single-bit parity|Detect 1-bit error|
|2D parity|Correct single bit errors|
|CRC (Cyclic Redundancy Check)|Industry standard; detects error in Ethernet, WiFi etc￼Extremely high CRC counter: Physical issue in the connection|

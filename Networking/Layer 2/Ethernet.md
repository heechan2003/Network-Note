---
type: concept
domain: networking
status: reviewed
---

# Ethernet
Ethernet is a family of IEEE 802.3 link-layer and physical-layer technologies.
Modern switched Ethernet normally uses full-duplex point-to-point links, where
collisions and CSMA/CD are not used.
 
## Ethernet Frame
![[Attachments/Networking/Ethernet/Exported image 20260724103611-0.png|Screenshot 20250806 at 9.26.02 PM.png]]

| Frame Field                 | Size    | Definition                                                                                                                                                                                                                       |
| --------------------------- | ------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Preamble                    | 7 bytes | Allows the receiver to synchronize; repeating `10101010` pattern                                                                                                                                                                 |
| SFD (Start Frame Delimiter) | 1 byte  | Marks the end of the preamble and start of the MAC frame; `10101011`                                                                                                                                                             |
| Type / Length               | 2 bytes | Values of 1536 (`0x0600`) or greater are EtherTypes; values of 1500 or less are payload lengths. Values 1501–1535 are reserved.<br><br>- IPv4: `0x0800`<br>- IPv6: `0x86DD`<br>- ARP: `0x0806`<br>- Common 802.1Q TPID: `0x8100` |
| FCS (Frame Check Sequence)  | 4 bytes | Detects corrupted data, uses CRC (Cyclic Redundancy Check)                                                                                                                                                                       |
 
Minimum untagged MAC frame size: 64 bytes from destination address through FCS
Untagged header plus FCS: 18 bytes
Minimum payload: 46 bytes; padding is added when necessary
 
## Ethernet Collision
### CSMA/CD (Carrier Sense Multiple Access with Collision Detection)
Classic shared, half-duplex Ethernet uses CSMA/CD. A station listens before
transmitting, sends a jam sequence after detecting a collision, and retries
after a randomized backoff. Switched full-duplex Ethernet does not use
CSMA/CD.
 
### Late Collision
Collision that occurs after the first 512 bits (64bytes / slot time) of the frame have been transmitted
- full-duplex/half-duplex mismatch
- Exceeded Ethernet Cable length limits / Defective hardware
- Should not occur on a correctly operating full-duplex switched Ethernet link
 
### Taking turns
Take turns sending data on a shared channel
- Polling / Token passing
 
## Error Detection
| Error-Detection Method        | Capability                                                                                                                                      |
| ----------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| Single-bit parity             | Detect 1-bit error                                                                                                                              |
| 2D parity                     | Correct single bit errors                                                                                                                       |
| CRC (Cyclic Redundancy Check) | Detects many transmission errors; Ethernet uses a 32-bit FCS. A rising CRC/FCS error counter often points to a physical-link or duplex problem. |

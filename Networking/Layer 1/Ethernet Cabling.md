---
type: concept
domain: networking
status: imported
aliases:
  - Wired Cabling
---

# Ethernet Cabling

## Cable Categories

IEEE 802.3 Ethernet standards
 
### Twisted Pair Cabling

![[Attachments/Networking/Ethernet Cabling/Exported image 20260724103312-0.png|Speed Common IEEE Informal Maximum Name Standard N...]]
![[Attachments/Networking/Ethernet Cabling/Exported image 20260724103314-1.png|Ethernet Standard Cable Maximum Supported Category...]]

### Fiber Cabling

![[Attachments/Networking/Ethernet Cabling/Exported image 20260724103316-2.png|Informal IEEE Speed Cable Type Maximum Name Standa...]]

Vendor-specific "10GBASE-ZR/ZX" optics exist for long-reach single-mode links,
but they are not an IEEE 10GBASE designation. Reach depends on the exact
transceiver, fiber plant, and optical link budget.
 
## Twisted Pair Cable

Two wires with equal and opposite signals  
Transmit +, Transmit - / Receive +, Receive -

- Twisting helps reject electromagnetic interference (EMI) and crosstalk
 
### Two Pairs - 10BASE-T and 100BASE-TX

![[Attachments/Networking/Ethernet Cabling/Exported image 20260724103317-3.png|Device Type Transmit Tx Pins Receive Rx Pins Route...]]

### Four Pairs - 1000BASE-T and 10GBASE-T

All four pairs carry data bidirectionally.
 
### Straight-through

Historically used between unlike MDI/MDI-X devices (for example, a PC and a
switch).

### Crossover

Historically used between like devices (for example, switch to switch).

- Specific pairs are swapped (3/6 with 1/2)

### Rollover

Used for management, configuring devices (PC to Console port)

- Pins are completely reversed (8 to 1, 2 to 7...)

### Auto-MDIX

Automatically detects the required MDI/MDI-X pin orientation and switches the
internal transmit/receive mapping when necessary. Because Auto-MDI-X is common,
the straight-through/crossover distinction is mainly relevant to older or
manually configured equipment.
 
## Shielding Notations / Transceivers

|   |   |
|---|---|
|U|Unshielded|
|S|Braided Shielding|
|F|Foil Shielding|
|UTP|Unshielded Twisted Pair|
|STP|Shielded Twisted Pair|
|SMF|Single Mode Fiber|
|MMF|Multi Mode Fiber|
|SFP|Small Form-factor pluggable|
 
(Overall Cable) / (Individual Pairs)TP

- E.g. Braided shielding around entire cable and foil around pair S/FTP
 
### SFP

Small form-factor pluggable (SFP-family) modules provide replaceable network
interfaces. Depending on the module and host port, they can support copper,
multimode fiber, single-mode fiber, or direct-attach cabling at specific speeds
and reaches.

- Hot-swappable when the host platform supports online insertion and removal
- The module, fiber type, wavelength, connector, and link at both ends must be
  compatible

![[Attachments/Networking/Ethernet Cabling/Exported image 20260724103319-4.png|SFP vs RJ45 Differences lightoptics 11937 SC SFP M...]]

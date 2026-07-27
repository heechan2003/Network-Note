## Cable Categories

IEEE 802.3 Ethernet standards
 
### Twisted Pair Cabling

![Speed Common IEEE Informal Maximum Name Standard N...](Exported%20image%2020260724103312-0.png)  
![Ethernet Standard Cable Maximum Supported Category...](Exported%20image%2020260724103314-1.png)  

### Fiber Cabling

![Informal IEEE Speed Cable Type Maximum Name Standa...](Exported%20image%2020260724103316-2.png)

|   |   |   |   |
|---|---|---|---|
|### 10GBASE-ZX|### 10Gbps|### Single-Mode|### 70km|
 
## Twisted Pair Cable

Two wires with equal and opposite signals  
Transmit +, Transmit - / Receive +, Receive -

- Twists protects against EMI (Electromagnetic Interference)
 
### 4 Pin - 10BASE-T, 100-BASE-T

![Device Type Transmit Tx Pins Receive Rx Pins Route...](Exported%20image%2020260724103317-3.png)  

### 8 pin - 1000BASE-T, 10GBASE-T

### bidrectional
 
### Straight-through

Unlike divces (e.g. PC to Switch)

### Crossover

Like Devices (e.g. Switch to Switch)

- Specific pairs are swapped (3/6 with 1/2)

### Rollover

Used for management, configuring devices (PC to Console port)

- Pins are completely reversed (8 to 1, 2 to 7...)

### Auto-MDIX

Automatically detects the cable type, device type and electronically switches the internal transimit/receive pairs if necessary.
 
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

Upgrade copper to fiber, just unplug SFP from copper and plug to fiber

- Hot-swappable: Plug the module in to switch while switch is powered on and running
- Modern full-duplex
- Single-mode fiber

![SFP vs RJ45 Differences lightoptics 11937 SC SFP M...](Exported%20image%2020260724103319-4.png)
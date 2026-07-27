---
type: concept
domain: networking
status: imported
aliases:
  - PoE
---

# Power over Ethernet (PoE)

Allow Power Sourcing Equipment (PSE) to provide power to Powered Devices (PD) over an Ethernet Cable

- Type 1: IEEE 802.3af / 15 Watts
- Type 2: IEEE 802.3at / 30 Watts
- UPoE Type 3: IEEE 802.3bt / 60 Watts
- UPoE Type 4: IEEE 802.3bt

![[Attachments/Networking/Power over Ethernet (PoE)/Exported image 20260724103340-0.png|PD Power cable AC PD PSE PD Free CCNA QoS Part 2 D...]]

PDs use DC / PSE converts AC to DC

- device connect to PoE-enabled port
- PSE (switch) sends low power signals
- determine how much power PD needs
 
## PoE Power Classification Override

Power Policing configured to prevent a PD from taking too much power

- Ignore device's class and use manually configure limit
- shutdown/err-disable port when exceeeds limit, syslog
 
## PoE Mode

|   |   |
|---|---|
|auto|enables PD detection, auto allocates power to PoE port after PD detection (default)|
|max|maximum watts allowed if no value specified / max wattage for value specified|
|static|enable PD detection, pre-allocate power for port before the switch discovers PD|

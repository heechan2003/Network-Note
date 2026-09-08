---
type: concept
domain: foundations
status: reviewed
aliases:
  - Power Supply
---

# Computer Power Supply
Computer components use direct current (DC), while utility mains supply alternating current (AC).
- A computer power supply converts mains AC into regulated DC rails such as +3.3 V, +5 V, and +12 V.
 
## AC (Alternating Current)
Direction of current constantly reverses
- Distributes electricity efficiently over long distances
 
## DC (Direct Current)
Current flows in one direction. A DC voltage can be constant or can vary while retaining the same polarity.
 
## Amp
The ampere is the SI unit of electric current. One ampere equals one coulomb of charge passing a point per second.
 
## Voltage
Electric potential difference between two points, measured in volts.
 
## Watt
Watts = Volts * Amps  
Measurement of real power use

|Voltage Rail|Typical Uses|
|---|---|
|+12V|PCIe adapters, hard drive motors, cooling fans|
|+5V|Motherboard components|
|+3.3V|M.2 slots, RAM slots, motherboard logic circuits|
|+5 VSB|Standby Voltage|
|-12 V|Legacy serial-port circuitry and other low-current legacy uses|
 
## 24-pin motherboard power
The ATX main power connector provides +3.3 V, +5 V, +12 V, -12 V, and +5 V standby, together with control and ground conductors. Connector compatibility depends on the motherboard and power-supply specifications.

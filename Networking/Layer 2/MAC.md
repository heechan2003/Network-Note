---
type: concept
domain: networking
status: imported
---

# Medium Access Protocol (MAC)

Ensures multiple devices can share a link
 
## MAC Address (Layer 2, Data Link Layer)

Used locally to get frame from one interface to another. 48 bit MAC addresses are burned into NIC

- Local interface on LAN has 48 bits (12 hexadecimals) MAC address and 32 bit IP address
- Globally Unique
- First 3 bytes are OUI (Organizationally Unique Identifier) assigned to the company
- Last 3 bytes are unique to the device itself
- UAA (Universally Administered Address) or LAA (Loacally Administered Address)
    - Identifiable by the 7th bit of MAC address, U/L bit (UAA: 0, LAA: 1)
    - Opposite meaning for IPv6 / inverted for EUI-64
- Ingress Traffic: Movement of data or traffic into a network or system
    - Fills CAM table as Dinamically-learned MAC addresses
- Egress Traffic: Movent of data out of a network or external destination
 
## Channel Partitioning

Pre-divide channels into slices/time frequency

- TDMA / FDMA: cellular (4g, 5g) rarely in wired LAN

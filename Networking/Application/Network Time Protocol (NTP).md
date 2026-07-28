---
type: concept
domain: networking
status: reviewed
aliases:
  - NTP
  - Network Time Protocol
sources:
  - https://www.rfc-editor.org/rfc/rfc5905
---

# Network Time Protocol (NTP)

Automatic syncing time over a network

- Synchronizes clocks to UTC-based time; NTP does not distribute a local time
  zone
- NTP clients request time from NTP servers
- Device can be NTP server and client at the same time
- Accuracy depends on clock quality, network asymmetry, delay variation,
  implementation, and source selection; LAN/WAN figures are not guarantees
- UDP port 123
 
## Stratum

Distance of an NTP server from the original reference clock

- Reference Clock: Atomic clock or GPS clock / stratum 0 within the NTP hierarchy
- NTP servers directly connected to reference clock: stratum 1, primary servers
- Strata 1 through 15 represent synchronized servers at increasing distance;
  stratum 16 means unsynchronized

![[Attachments/Networking/Network Time Protocol (NTP)/Exported image 20260724140547-0.png|Reference clocks stratum 0 Stratum 1 NTP servers o...]]

---
type: concept
domain: networking
status: imported
aliases:
  - NTP
  - Network Time Protocol
---

# Network Time Protocol (NTP)

Automatic syncing time over a network

- Uses UTP timezone
- NTP clients request time from NTP servers
- Device can be NTP server and client at the same time
- NTP server in same LAN: ~1 millisecond accuracy
- NTP server over WAN/Internet: ~50 milliseconds accuracy
- UDP port 123
 
## Stratum

Distance of an NTP server from the original reference clock

- Reference Clock: Atomic clock or GPS clock / stratum 0 within the NTP hierarchy
- NTP servers directly connected to reference clock: stratum 1, primary servers
- Maximum Stratum 15

![[Attachments/Networking/Network Time Protocol (NTP)/Exported image 20260724140547-0.png|Reference clocks stratum 0 Stratum 1 NTP servers o...]]

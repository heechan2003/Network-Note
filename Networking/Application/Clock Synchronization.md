---
type: concept
domain: networking
status: draft
aliases:
  - NTP
  - Network Time Protocol
  - Network Time Protocol (NTP)
  - PTP
  - Precision Time Protocol
sources:
  - https://www.rfc-editor.org/rfc/rfc5905
commands:
  - "[[Networking/Cisco IOS/Commands/Clock Synchronization (Cisco IOS)|Clock Synchronization (Cisco IOS)]]"
---

# Clock Synchronization
Keeping device clocks aligned to a common time reference across a network
- Makes timestamps from different devices comparable

## Clocks
**Software Clock (System Clock)**
Counter OS keeps in RAM / Clock that everything uses
- Gone on reboot, start from default date (1993 or 2002) unless seeded

**Hardware Clock (RTC / Calendar)**
Dedicated low-power chip with own crystal and a battery
- Keeps time while device is powered off giving software clock approximate starting time at boot

## Network Time Protocol (NTP)
Automatic syncing time over a network
- Synchronizes clocks to UTC-based time; NTP does not distribute a local time zone
- UDP port 123
- Convergence takes minutes / NTP gradually slews clock rate instead of jumping instantly, multiple polls needed to get a stable offset
- Accuracy depends on clock quality, network asymmetry, delay variation, implementation, and source selection; LAN/WAN figures are not guarantees

### NTP Modes
Device can be NTP server and client at the same time

| Mode             | Function                                                |
| ---------------- | ------------------------------------------------------- |
| Client           | Adjust clock based on time of NTP server                |
| Server           | Synchronizes the clock of other devices                 |
| Symmetric Active | Used between NTP devices to synchronize with each other |

### Stratum
Distance of an NTP server from the original reference clock
- Reference Clock: Atomic clock or GPS clock / stratum 0 within the NTP hierarchy
- NTP servers directly connected to reference clock: stratum 1, primary servers
- Strata 1 through 15 represent synchronized servers at increasing distance;  stratum 16 means unsynchronized
![[Attachments/Networking/Network Time Protocol (NTP)/Exported image 20260724140547-0.png|Reference clocks stratum 0 Stratum 1 NTP servers o...]]

### NTPv4
Extension that supports IPv4 and IPv6
- NPTv3 Backward compatible, new features
- Time synchronization is more precise and faster
- Stronger Security: Public key cryptography, x509 certificates
- Sends unicast, multicast or IPv4 broadcast

### Access Control
Restricts which sources can query, be queried by, or synchronize with the device
- All NTP access is allowed with no restriction configured
- Access levels are evaluated in order of decreasing trust, first match applies
- Time Requests: NTP client polls for the current time
- Control Queries: queries asking NTP status (associations or statistics)

| Access Level | Time Requests | Control Queries | Synchronization            |
| ------------ | ------------- | --------------- | -------------------------- |
| peer         | Allowed       | Allowed         | Allowed to that source     |
| serve        | Allowed       | Allowed         | Not allowed to that source |
| serve-only   | Allowed       | Not allowed     | Not allowed                |
| query-only   | Not allowed   | Allowed         | Not allowed                |
Kiss-of-death (KOD): Denied client can be sent a packet telling it to back off its polling rate rather than being silently ignored
- NTP processing can also be disabled per interface

## Precision Time Protocol (PTP)
Measures and compensates for delays / Accurate up to less than a microsecond, measured in nanoseconds
- Useful in scenarios where very accurate timing is required
- Best works with hardware support (NIC with PTP)
- IEEE 1588 / IEEE 1588g-2022 has new terminologies instead of master/slave
- Profile: preset of PTP options (transport, delay mechanism, BMCA rules)
	- device runs one profile at a time

### PTP Synchronization
Synchronizes by exchanging timestamped messages and storing time message is sent and received / Slave calculates delay and offset, updates clock accordingly
- Master Role (timeTransmitter): Time source
- Slave Role (timeReceiver): Time Receiver

![[Clock Synchronization-img-20260909-195112.png]]
1. Master periodically sends sync message at 09:00:00 = T1 value
	1. If Hardware supports PTP: One step message exchange
		- Only sends one sync message with T1
	2. If it doesn't: Two-step message exchange
		- Sending follow-up message including T1 value
2. Slave clock stores time received as T2 value = 09:00:11
3. Slave sends delay request message after receiving follow-up message / Slave stores time it sent the message as T3 value  = 09:00:12
4. Master receives it at 09:00:03 and stores it as T4 value and replies immediately with delay response message
5. Slave now has four timestamps / calculates delay and offset to synchronize correctly to 09:00:15 - 10 sec + 1 sec = 09:00:06
	- delay = `((t2 - t1) + (t4 - t3)) / 2` = 1 second
	- offset = `((t2 - t1) - (t4 - t3)) / 2` = 10 seconds

### PTP Clock Types
![[Clock Synchronization-img-20260909-200625.png]]

| Types                                   | Function                                                                                                                                                                                                                     |
| --------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Grandmaster Clock (GMC)                 | Primary source of time connected to reliable time source (GPS, atomic clock)                                                                                                                                                 |
| Ordinary Clock (OC)                     | Runs PTP on only one of its interfaces<br>Can be slave or master                                                                                                                                                             |
| Boundary Clock (BC)                     | Runs PTP on two or more interfaces<br>Can synchronize one network segment with another<br>Upstream interface connected to GMC as slave Downstream interface connects to other clock as master                                |
| End-to-End Transparent Clock (E2E TC)   | Adds only its residence time (time the message spent inside the switch) to the correction field<br>Link delay is not measured: master and slave measure the whole path with `Delay_Req`/`Delay_Resp`                         |
| Peer-to-Peer Transparent Clock (P2P TC) | Adds its residence time plus the delay of the incoming link to the correction field<br>Measures each link's delay with its neighbor using `Pdelay_Req`/`Pdelay_Resp`/`Pdelay_Resp_Follow_Up`, with no end-to-end `Delay_Req` |
### Best Master Clock Algorithm (BMCA)
Compares announce messages to decide master clock
- Priority1: value from 0 - 255
- Class: Decided on source of clock / Default = 248, Clock connected to GPS = 6
- Accuracy: How accurate to the "true time"
- Variance: Stability of Clock
- Priority2: value from 0 - 255
- Identity: 8-byte number usually based on device's MAC address

### PTP Messages
Event Messages

| Event Message | Function                                   |
| ------------- | ------------------------------------------ |
| Sync          | Sent by master periodically                |
| Delay_Req     | Sent by slave to request delay measurement |

General messages are not time-critical and don't have timestamps

| General Message | Function                                                                  |
| --------------- | ------------------------------------------------------------------------- |
| Announce        | Sent by GMC containing information about clock (quality, class, accuracy) |
| Management      | Used to access Management Information Base (MIB) of PTP devices           |
| Signal          | Used for non-time-critical communication between clocks                   |
| Follow_up       | Sent by master after sync in two-step message exchange                    |
| Delay_Resp      | Sent by master response to Delay_Req (T4 value)                           |

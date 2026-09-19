---
type: command
domain: networking
status: reviewed
---

# Clock Synchronization (Cisco IOS)
## NTP
### Verification
```text
# show clock
# show clock detail
# show calendar
# show ntp associations
# show ntp status
```
`clock`: software clock
`calendar`: hardware clock
`show ntp associations`
- \* sys.peer: synced NTP server
- \# selected: backup server that passed the selection algorithm
- + candidate: still in pool, contributing to combining calculation but not primary
- ~ configured: not a ranking at all, flag meaning association was manually configured (peer/server)
- `when`: seconds since the last response from that peer
- `offset`: time difference between local clock and that peer / milliseconds
- `delay`: round-trip network delay to that peer / milliseconds
- `reach`: octal 8-bit poll history
	- 377: last 8 polls all answered
	- lower: some unanswered
	- 0: none answered

### Manual Time
```text
# clock set <hh:mm:ss> <day> <month> <year>
# calendar set <hh:mm:ss> <day> <month> <year>
```
calendar commands apply only to devices with a hardware calendar

### Hardware Calendar
```text
# clock update-calendar
# clock read-calendar
```

### Associations
```text
(config)# clock timezone <zone-name> <hours-offset> [<minutes-offset>]
(config)# ntp source <interface-name>
(config)# ntp server <server-address> [prefer] [version 4]
(config)# ntp peer <peer-address>
(config)# ntp master [<stratum>]
(config-if)# ntp multicast [client] <multicast-address> [version 4]
(config-if)# ntp broadcast [client]
```

`ntp source`: pins the source interface for egress NTP packets / typically loopback address for stable identity for NTP relationship
`ntp server`: configures a client/server association
`ntp peer` configures a symmetric active association
`ntp master` makes the device serve its local clock as a reference
- use it only when an intentionally isolated network has no better time source
- Default configured stratum is 8
`multicast/broadcast`: associate multiple devices

### Authentication
```text
(config)# ntp authenticate
(config)# ntp authentication-key <key-number> md5 <key>
(config)# ntp trusted-key <key-number>
(config)# ntp server <server-address> key <key-number>
```
legacy symmetric-key NTP authentication

![[Attachments/Networking/NTP (Cisco IOS)/Exported image 20260724103157-0.png|R3configntp authenticate R3configntp authenticatio...]]

### NTP Access Control
```text
(config)# ntp access-group {peer | serve | serve-only | query-only} <acl> [kod]
(config-if)# ntp disable
```
Filters NTP by source address using a standard or extended ACL
- all access is allowed without `ntp access-group` present / Implicit deny once configured

`ntp access-group`
Processing order when several are configured:
first match applies / `peer` > `serve` > `serve-only` > `query-only`
- `peer`: allow time requests and control queries, and allow this device to synchronize to matching servers
- `serve`: allow time requests and control queries, but not synchronization to those sources
- `serve-only`: allow time requests only
- `query-only`: allow control queries only
- `kod`: send a kiss-of-death packet to a denied client so it backs off its polling

`ntp disable`: stop an interface from processing incoming NTP packets, restricting NTP to chosen interfaces

## PTP
### Verification
```text
# show ptp clock
# show ptp parent
# show ptp port
# show ptp foreign-master-record
# show ptp time-property
```

### Clock Mode
```text
(config)# ptp mode {boundary {delay-req | pdelay-req} | ordinary {delay-req | pdelay-req} | e2etransparent | p2ptransparent} [domain <domain-number>]
```
`delay-req`: boundary/ordinary clock measures path delay using the delay-request/delay-response mechanism
`pdelay-req`: boundary/ordinary clock measures path delay using the peer delay-request mechanism (pairs with p2p transparent clocks)
`domain`: PTP clock domain number, must match between clock members exchanging sync (0-127, default 0)

### Best Master Clock Selection
```text
(config)# ptp priority1 <value>
(config)# ptp priority2 <value>
```

### Interface / Port Configuration
```text
(config-if)# ptp enable
(config-if)# ptp announce {interval <log-mean-interval> | timeout <count>}
(config-if)# ptp sync interval <log-mean-interval>
(config-if)# ptp delay-req interval <log-mean-interval>
(config-if)# ptp transport ipv4 udp
```
`ptp enable`: enables PTP processing on the interface
`announce`/`sync`/`delay-req interval`: tune message rates; smaller (more negative) log-mean-interval sends more frequently
`announce timeout`: number of missed Announce messages before declaring the master lost

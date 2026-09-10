---
type: command
domain: networking
status: reviewed
---

# NTP (Cisco IOS)
## Verification
```text
# show clock
# show clock detail
# show calendar
# show ntp associations
# show ntp status
```

`show clock`: leading asterisk indicates that the time is not authoritative
`clock`: software clock
`claendar`: hardware clock

## Manual Time
```text
# clock set <hh:mm:ss> <day> <month> <year>
# calendar set <hh:mm:ss> <day> <month> <year>
```
calendar commands apply only to devices with a hardware calendar

## Hardware Calendar
```text
# clock update-calendar
# clock read-calendar
```

## Associations
```text
(config)# clock timezone <zone-name> <hours-offset> [<minutes-offset>]
(config)# ntp source <interface-name>
(config)# ntp server <server-address> [prefer] [version 4]
(config)# ntp peer <peer-address>
(config)# ntp master [<stratum>]
(config-if)# ntp multicast [client] <multicast-address> [version 4]
(config-if)# ntp broadcast [client]
```

`ntp source`: selects the source interface for NTP packets
`ntp server`: configures a client/server association
`ntp peer` configures a symmetric active association
`ntp master` makes the device serve its local clock as a reference
- use it only when an intentionally isolated network has no better time source
- Default configured stratum is 8
`multicast/broadcast`: associate multiple devices

## Authentication
```text
(config)# ntp authenticate
(config)# ntp authentication-key <key-number> md5 <key>
(config)# ntp trusted-key <key-number>
(config)# ntp server <server-address> key <key-number>
```
legacy symmetric-key NTP authentication

![[Attachments/Networking/NTP (Cisco IOS)/Exported image 20260724103157-0.png|R3configntp authenticate R3configntp authenticatio...]]

## NTP Access Control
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

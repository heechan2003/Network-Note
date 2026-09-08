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
# show ntp associations
# show ntp status
```

In `show clock`, a leading asterisk indicates that the time is not
authoritative.

## Manual Time
```text
# clock set <hh:mm:ss> <day> <month> <year>
# calendar set <hh:mm:ss> <day> <month> <year>
```

The calendar commands apply only to devices with a hardware calendar.

## Hardware Calendar
```text
# clock update-calendar
# clock read-calendar
```

## Associations
```text
(config)# clock timezone <zone-name> <hours-offset> [<minutes-offset>]
(config)# ntp source <interface-name>
(config)# ntp server <server-address> [prefer]
(config)# ntp peer <peer-address>
(config)# ntp master [<stratum>]
```

`ntp source` selects the source interface for NTP packets. `ntp server`
configures a client/server association, while `ntp peer` configures a symmetric
active association. `ntp master` makes the device serve its local clock as a
reference; use it only when an intentionally isolated network has no better
time source. Its default configured stratum is 8 on common IOS releases, but
platform and release behavior should be checked.

## Authentication
```text
(config)# ntp authenticate
(config)# ntp authentication-key <key-number> md5 <key>
(config)# ntp trusted-key <key-number>
(config)# ntp server <server-address> key <key-number>
```

This is legacy symmetric-key NTP authentication. Key storage and supported
algorithms vary by IOS/IOS XE release; protect configuration secrets and prefer
current platform guidance.

![[Attachments/Networking/NTP (Cisco IOS)/Exported image 20260724103157-0.png|R3configntp authenticate R3configntp authenticatio...]]

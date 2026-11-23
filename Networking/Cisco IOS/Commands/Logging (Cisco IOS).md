---
type: command
domain: networking
status: reviewed
concepts:
  - "[[Networking/Operations/Syslog|syslog]]"
---

# Logging (Cisco IOS)
Cisco IOS commands for local logging and syslog.
Syntax and supported destinations vary by platform and release.

## Local Destinations
```text
# show logging
(config)# logging console [<severity-level>]
(config)# logging monitor [<severity-level>]
(config)# logging buffered [<buffer-size>] [<severity-level>]
```
Set the maximum severity sent to the console, terminal monitor, or in-memory buffer
- Severity `debugging` (7) includes every severity.
- `<buffer-size>` reserves that many bytes of RAM for the log buffer, read back with `show logging`

## Remote Syslog
```text
(config)# logging host <server-address>
(config)# logging trap <severity-level>
```
`logging host` configures a remote syslog destination
`logging trap` sets the least severe level (highest number) sent to remote servers; default informational (6), so everything except debugging

## Timestamps and Sequencing
```text
(config)# service timestamps {debug | log} {uptime | datetime [msec] [localtime] [show-timezone] [year]}
(config)# service sequence-numbers
```
`datetime` uses the system clock
`uptime` uses time since boot
`localtime` uses the configured time zone instead of UTC
- Without `localtime`, timestamps are UTC and will not match `show clock` on a device set to a local zone
- Keep UTC when correlating messages across time zones

## Configuration Change Notification
Records who and what configuration they changed
```text
# archive
# show archive log config all
(config)# archive
(config-archive)# log config
(config-archive-log-cfg)# logging-enable
(config-archive-log-cfg)# logging size <entries>
(config-archive-log-cfg)# notify syslog
(config-archive-log-cfg)# hidekeys
```
`logging size`: default 100 entries
`notify syslog`: send changes to syslog server
`hidekeys`: disable password entry storage

## CLI Synchronization
```text
(config-line)# logging synchronous
```
`logging synchronous` redraws partially entered CLI input after an unsolicited console or terminal message

---
type: command
domain: networking
status: reviewed
---

# Logging (Cisco IOS)
Syntax and supported destinations vary by platform and release.

## Local Destinations
```text
(config)# logging console [<severity-level>]
(config)# logging monitor [<severity-level>]
(config)# logging buffered [<buffer-size>] [<severity-level>]
```

These commands set the maximum severity sent to the console, terminal monitor,
or in-memory buffer. Severity `debugging` (7) includes every severity.

## Remote Syslog
```text
(config)# logging host <server-address>
(config)# logging trap <severity-level>
```

`logging host` configures a remote syslog destination. `logging trap` sets the
maximum severity sent to configured remote servers.

## Timestamps and Sequencing
```text
(config)# service timestamps log [datetime | uptime] [<options>]
(config)# service sequence-numbers
```

`datetime` uses the system clock; `uptime` uses time since boot.

## CLI Synchronization
```text
(config-line)# logging synchronous
```

`logging synchronous` redraws partially entered CLI input after an unsolicited
console or terminal message.

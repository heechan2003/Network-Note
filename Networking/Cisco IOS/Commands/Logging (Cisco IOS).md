---
type: command
domain: networking
status: reviewed
---

# Logging (Cisco IOS)

Syntax and supported destinations vary by platform and release.

```text
! Global configuration mode
logging console [severity-level]
logging monitor [severity-level]
logging buffered [buffer-size] [severity-level]
```

These commands set the maximum severity sent to the console, terminal monitor,
or in-memory buffer. Severity `debugging` (7) includes every severity.

```text
logging host server-address
logging trap severity-level
```

`logging host` configures a remote syslog destination. `logging trap` sets the
maximum severity sent to configured remote servers.

```text
service timestamps log [datetime | uptime] [options]
service sequence-numbers
```

`datetime` uses the system clock; `uptime` uses time since boot.

```text
! Line configuration mode
logging synchronous
```

`logging synchronous` redraws partially entered CLI input after an unsolicited
console or terminal message.

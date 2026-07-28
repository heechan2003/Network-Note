---
type: command
domain: networking
status: reviewed
---

# Inline Power (Cisco IOS)

Cisco Inline Power is Cisco's legacy name for Power over Ethernet (PoE). Command
availability and policing behavior vary by switch model and IOS/IOS XE release.

```text
power inline police [action {errdisable | log}]
```

```text
errdisable: shut down the interface and generate a syslog message when the
powered device exceeds the allowed power
```

```text
log: generate a syslog message without shutting down the interface
```

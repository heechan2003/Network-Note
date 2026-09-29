---
type: command
domain: networking
status: reviewed
concepts:
  - "[[Networking/Layer 1/Power over Ethernet (PoE)|Power over Ethernet (PoE)]]"
---

# Inline Power (Cisco IOS)
Cisco Inline Power is Cisco's legacy name for Power over Ethernet (PoE). Command
availability and policing behavior vary by switch model and IOS/IOS XE release.

## Policing
```text
(config-if)# power inline police [action {errdisable | log}]
```

The action options are:
- `errdisable`: shut down the interface and generate a syslog message when the powered device exceeds the allowed power
- `log`: generate a syslog message without shutting down the interface

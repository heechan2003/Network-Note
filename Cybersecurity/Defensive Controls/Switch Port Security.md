---
type: concept
domain: cybersecurity
status: reviewed
aliases:
  - Port Security
---

# Switch Port Security
On supported switches, port security limits which source MAC addresses are
accepted on a Layer 2 port. It is a local anti-spoofing/containment control, not
strong endpoint identity: MAC addresses can be copied.
- The configured violation mode determines what happens when an unauthorized source MAC address appears. On many Catalyst platforms, shutdown is the default mode once port security is enabled.

![[Attachments/Cybersecurity/Switch Port Security/Exported image 20260724141320-0.png|PC1 Port security only allow source MAC address A....]]

Cisco IOS commands: [[Networking/Cisco IOS/Commands/Port Security (Cisco IOS)|Port Security (Cisco IOS)]]

## Configuration
On common Catalyst defaults, the maximum is one secure MAC address and
violation mode is shutdown, but port security itself is disabled until
configured. A dynamically learned secure address is not written to the running
configuration unless sticky learning is enabled. Defaults and feature support
vary by platform.

![[Attachments/Cybersecurity/Switch Port Security/Exported image 20260724141321-1.png|Port security allowed MACs max 2 1 C.C.C manually ...]]

## Violation Modes
| Mode | Behavior |
|---|---|
| Shutdown | Places the port in an error-disabled state, which [[Networking/Cisco IOS/Commands/Errdisable Recovery (Cisco IOS)\|errdisable recovery]] can reverse, and generates a syslog/SNMP notification according to platform configuration. Violation-counter behavior is platform-specific. |
| Restrict | Switch discards traffic from unauthorized MAC addresses.<br>Interface not disabled.<br>Violations are counted and notifications can be generated, subject to platform behavior and rate limiting. |
| Protect | Switch discards traffic from unauthorized MAC addresses.<br>Interface not disabled.<br>Typically does not generate a violation notification or increment the violation counter; verify platform behavior. |

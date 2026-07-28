---
type: concept
domain: cybersecurity
status: imported
aliases:
  - Port Security
---

# Switch Port Security

Allows control over which source MAC addresses are allowed to enter the switchport.

- Action taken if unauthorized source MAC address enters the port
  - Default: place the interface in an `err-disabled` state

![[Attachments/Cybersecurity/Switch Port Security/Exported image 20260724141320-0.png|PC1 Port security only allow source MAC address A....]]

## Configuration

Can be Configured Manually ie. Maximum number of MAC addresses.
Default - First source MAC adress that enters the interface is allowed and configured.

![[Attachments/Cybersecurity/Switch Port Security/Exported image 20260724141321-1.png|Port security allowed MACs max 2 1 C.C.C manually ...]]

## Violation Modes

| Mode | Behavior |
|---|---|
| Shutdown | Shutdown port by placing it in an err-disabled state.<br>Generates a Syslog and/or SNMP message when interface is disabled.<br>Violation counter is set to 1. |
| Restrict | Switch discards traffic from unauthorized MAC addresses.<br>Interface not disabled.<br>Syslog and/or SNMP message each time an auauthorized MAC is detected.<br>Violation counter incremented by 1 for each unathorized frame. |
| Protect | Switch discards traffic from unauthorized MAC addresses.<br>Interface not disabled.<br>Does not generate Syslog and/or SNMP msg.<br>Does not increment violation counter. |

## Related Notes

- [[Networking/Cisco IOS/Commands/Port Security (Cisco IOS)|Port security commands for Cisco IOS]]

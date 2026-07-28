---
type: command
domain: networking
status: imported
---

# Port Security (Cisco IOS)

```text
show port-security
show port-security interface interface-id
show mac address-table secure
```

Useful output includes port status, violation mode, maximum and current secure
addresses, violation count, and aging settings. In absolute aging, an address
ages after the configured interval. In inactivity aging, activity from the
address restarts the timer.

```text
! Interface configuration mode
switchport
switchport mode access
switchport port-security
```

Port-security support on access, voice, and trunk ports is platform-dependent.
Configure the intended Layer 2 mode before enabling it.
 
```text
switchport port-security mac-address mac-address
switchport port-security maximum number
switchport port-security violation {protect | restrict | shutdown}
```
 
```text
switchport port-security aging time minutes
switchport port-security aging type {absolute | inactivity}
switchport port-security aging static
```

`aging static` enables aging for statically configured secure addresses; it
does not disable manual secure-address configuration. Defaults and whether
sticky addresses participate in aging vary by platform.
 
```text
switchport port-security mac-address sticky
```

Sticky learning writes learned secure MAC addresses into the running
configuration. Save the configuration if those entries must survive a reload.
After resolving a shutdown-mode violation, use `shutdown` followed by
`no shutdown`, or configured errdisable recovery if appropriate.

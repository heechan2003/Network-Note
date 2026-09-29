---
type: command
domain: networking
status: reviewed
concepts:
  - "[[Cybersecurity/Defensive Controls/Switch Port Security|switch port security]]"
---

# Port Security (Cisco IOS)

## Verification
```text
# show port-security
# show port-security interface <interface-id>
# show mac address-table secure
```

Useful output includes port status, violation mode, maximum and current secure addresses, violation count, and aging settings
- In absolute aging, an address ages after the configured interval
- In inactivity aging, activity from the address restarts the timer

## Activation
```text
(config-if)# switchport mode access
(config-if)# switchport port-security
```

Configure the intended Layer 2 mode before enabling it

## Secure Addresses and Violations
```text
(config-if)# switchport port-security mac-address <mac-address>
(config-if)# switchport port-security maximum <maximum-addresses>
(config-if)# switchport port-security violation {protect | restrict | shutdown}
```

## Aging
```text
(config-if)# switchport port-security aging time <minutes>
(config-if)# switchport port-security aging type {absolute | inactivity}
(config-if)# switchport port-security aging static
```

`aging static` enables aging for statically configured secure addresses
- does not disable manual secure-address configuration

## Sticky Learning
```text
(config-if)# switchport port-security mac-address sticky
```

Sticky learning writes learned secure MAC addresses into the running
configuration
- Save the configuration if those entries must survive a reload
- After resolving a shutdown-mode violation, use `shutdown` followed by `no shutdown`, or configured errdisable recovery

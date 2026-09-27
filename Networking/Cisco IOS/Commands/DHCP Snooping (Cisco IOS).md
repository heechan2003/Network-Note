---
type: command
domain: networking
status: reviewed
---

# DHCP Snooping (Cisco IOS)
Cisco IOS commands for [[Cybersecurity/Defensive Controls/DHCP Snooping|DHCP snooping]].

## Verification
```text
# sh ip dhcp snooping binding
```

## Activation
- `(config)# ip dhcp snooping`: enable DHCP snooping globally
- `(config)# ip dhcp snooping vlan <vlan-id>`: enable DHCP snooping for a VLAN

Require both above commands to enable dhcp snooping
- `(config)# no ip dhcp snooping information option`: disable DHCP option 82 insertion

## Interface Controls
- `(config-if)# ip dhcp snooping trust`: configure the port as trusted
- `(config-if)# ip dhcp snooping limit rate <packets-per-second>`: limit incoming DHCP messages on the interface

limit crossed: interface becomes err-disabled

---
type: command
domain: networking
status: reviewed
concepts:
  - "[[Networking/Layer 2/Network Switch (Bridge)|switch]]"
---

# MAC Address Table (Cisco IOS)
Cisco IOS commands for the MAC address table that a switch builds through self-learning.

## Verification
```text
# show mac address-table [dynamic vlan <vlan-id>]
```

## Dynamic Entries
```text
# clear mac address-table dynamic address <mac-address>
# clear mac address-table dynamic interface <interface-id>
```

These commands clear matching dynamic entries. Exact syntax varies by platform.

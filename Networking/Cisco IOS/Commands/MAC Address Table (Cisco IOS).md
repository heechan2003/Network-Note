---
type: command
domain: networking
status: reviewed
---

# MAC Address Table (Cisco IOS)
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

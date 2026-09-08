---
type: command
domain: networking
status: reviewed
---

# NAT (Cisco IOS)
## Verification
```text
# show ip nat translations
# show ip nat statistics
```

## Translation Removal
```text
# clear ip nat translation *
```

The clear command removes removable translation entries; active or static
entries can behave differently by platform and configuration.

## Static NAT
```text
(config)# ip nat inside source static <inside-local-address> <inside-global-address>
```

This command creates a static one-to-one inside-source translation.

## Dynamic NAT
```text
(config)# ip nat pool <pool-name> <start-address> <end-address> prefix-length <prefix-length>
```

This command creates an address pool for dynamic NAT.

```text
(config)# ip nat inside source list <acl-name-or-number> pool <pool-name> [overload]
```

Without `overload`, matching inside-local addresses use addresses from the
pool. With `overload`, multiple translations can share global addresses by
using transport-layer identifiers where applicable.

## PAT
```text
(config)# ip nat inside source list <acl-name-or-number> interface <interface-name> overload
```

This form overloads the address assigned to the named interface.

## Interface Roles
```text
(config-if)# ip nat inside
(config-if)# ip nat outside
```

These commands identify NAT inside and outside interfaces.

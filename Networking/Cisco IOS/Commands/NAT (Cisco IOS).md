---
type: command
domain: networking
status: reviewed
---

# NAT (Cisco IOS)

```text
show ip nat translations
show ip nat statistics
clear ip nat translation *
```

The clear command removes removable translation entries; active or static
entries can behave differently by platform and configuration.

```text
! Global configuration mode
ip nat inside source static inside-local-address inside-global-address
ip nat pool pool-name start-address end-address prefix-length prefix-length
```

The first command creates a static one-to-one inside-source translation. The
second creates an address pool for dynamic NAT.

```text
ip nat inside source list acl-number-or-name pool pool-name [overload]
```

Without `overload`, matching inside-local addresses use addresses from the
pool. With `overload`, multiple translations can share global addresses by
using transport-layer identifiers where applicable.

```text
ip nat inside source list acl-number-or-name interface interface-name overload
```

This form overloads the address assigned to the named interface.

```text
! Interface configuration mode
ip nat inside
ip nat outside
```

These commands identify NAT inside and outside interfaces.

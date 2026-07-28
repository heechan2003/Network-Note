---
type: command
domain: networking
status: reviewed
---

# VRF (Cisco IOS)

```text
show vrf
show ip route vrf vrf-name
ping vrf vrf-name destination-address
```

Modern IOS/IOS XE syntax:

```text
! Global configuration mode
vrf definition vrf-name

! Interface configuration mode
vrf forwarding vrf-name
```

Legacy IPv4-only VRF syntax:

```text
ip vrf vrf-name
ip vrf forwarding vrf-name
```

Assigning or changing an interface's VRF removes its configured IP addresses on
many IOS/IOS XE platforms. Apply the VRF first, then configure the addresses,
and verify the exact behavior on the target release.

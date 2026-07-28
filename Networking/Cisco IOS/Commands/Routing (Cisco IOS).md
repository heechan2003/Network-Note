---
type: command
domain: networking
status: imported
---

# Routing (Cisco IOS)

```text
show ip route
```

Common route-source codes include:

- `L`: local host route for an address assigned to the router
- `C`: directly connected network
- `S`: static route
- `O`: route learned through OSPF

Values in brackets are shown as `[administrative-distance/metric]`.

```text
show ip protocols
```

This reports configured IPv4 routing protocols and many of their parameters.
Router-ID selection is protocol- and platform-specific. For OSPF, explicitly
configure a stable router ID rather than relying on automatic selection.

```text
router rip
router eigrp autonomous-system
router ospf process-id
```

```text
clear ip ospf process
```

This restarts the local OSPF process and its adjacencies; use it cautiously.

```text
show ip ospf neighbor
show ip ospf interface [interface-name]
show ip ospf database
```
 
```text
! Global configuration mode
ip route destination-address mask next-hop-address [distance]
ip route destination-address mask exit-interface [distance]
ip route destination-address mask exit-interface next-hop-address [distance]
```

The final value is administrative distance, not a route metric. A next-hop-only
route is recursively resolved. An exit-interface-only route is most suitable
for point-to-point links; on a multi-access Ethernet network it can cause the
router to resolve each destination as if it were directly connected. A fully
specified route supplies both interface and next hop.

```text
clear ip route *
clear ip route address
```

These operational commands clear matching IPv4 routes. Routing protocols may
reinstall learned routes; behavior varies by route source and platform.

```text
! OSPF router configuration mode
router-id router-id
```

`auto-summary` is a legacy RIP/EIGRP behavior that summarizes at classful
boundaries. Availability and defaults vary by protocol and IOS release. RIPv1
is inherently classful; use RIPv2 or another current routing protocol where
classless routing is required.

```text
network address wildcard-mask area area-id
```

In OSPF router configuration mode, this selects matching interfaces and assigns
them to an area. RIP and EIGRP use different `network` syntax; do not copy the
OSPF form into those processes.

```text
passive-interface interface-id
passive-interface default
no passive-interface interface-id
```

For OSPF and EIGRP, a passive interface does not form neighbors or send routing
protocol packets, but its connected prefix can still be advertised. Exact RIP
behavior differs.

```text
maximum-paths path-count
```

This sets the maximum number of eligible parallel routes; equal- or
unequal-cost behavior depends on the routing protocol and its other settings.

```text
default-information originate [always]
```

In OSPF, the command normally advertises a default only when one exists in the
local routing table. The `always` keyword removes that prerequisite.

```text
auto-cost reference-bandwidth megabits-per-second
```

Configure the same value throughout the OSPF domain and high enough to
differentiate relevant link speeds. On common IOS releases, the default
reference bandwidth is 100 Mbit/s and calculated costs have a minimum of 1.

```text
! Interface configuration mode
ip ospf cost cost
ip ospf process-id area area-id
ip ospf network network-type
```

Examples of OSPF network types include `broadcast` and `point-to-point`.
Choose the type to match the Layer 2 topology; it is not determined solely by
whether the interface is Ethernet or serial.

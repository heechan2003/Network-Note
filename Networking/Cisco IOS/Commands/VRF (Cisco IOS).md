---
type: command
domain: networking
status: verified
sources:
  - https://www.cisco.com/c/en/us/td/docs/routers/ios/config/17-x/ip-routing/b-ip-routing/m_mp-multi-vrf-vrf-lite.html
  - https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9600/software/release/17-17/configuration_guide/rtng/b_1717_rtng_9600_cg/configuring_vrf_lite.html
last_verified: 2026-09-01
---

# VRF (Cisco IOS)
Cisco IOS commands for [[Networking/Layer 3/Virtual Routing and Forwarding (VRF)|VRF]].

## Verification
```text
# show vrf [detail]
# show ip vrf interfaces
# show ip route vrf <vrf-name> [<ipv4-prefix>]
# show ipv6 route vrf <vrf-name>
# show ip cef vrf <vrf-name> [<ipv4-prefix>]
# ping vrf <vrf-name> <destination-address>
# traceroute vrf <vrf-name> <destination-address>
```

## Modern IOS/IOS XE
### Definition
```text
(config)# vrf definition <vrf-name>
(config-vrf)# address-family ipv4
(config-vrf-af)# exit-address-family
(config-vrf)# address-family ipv6
(config-vrf-af)# exit-address-family
```

### Interface Assignment
```text
(config-if)# vrf forwarding <vrf-name>
(config-if)# ip address <ipv4-address> <subnet-mask>
(config-if)# ipv6 address <ipv6-prefix>/<prefix-length>
```

## Static Routes
```text
(config)# ip route vrf <vrf-name> <destination-prefix> <subnet-mask> {<next-hop-address> | <exit-interface>}
(config)# ipv6 route vrf <vrf-name> <destination-prefix>/<prefix-length> {<next-hop-address> | <exit-interface>}
```

The route is installed only in the specified VRF
Inter-VRF or global-to-VRF route leaking requires additional explicit configuration

## Legacy IPv4-Only
### Definition
```text
(config)# ip vrf <vrf-name>
```

### Interface Assignment
```text
(config-if)# ip vrf forwarding <vrf-name>
```

Apply the VRF first, then configure the addresses
- Binding interface to VRF removes IPv4/IPv6 addresses of the interface

## OSPF (VRF-Lite CE)
```text
(config-router)# capability vrf-lite
```
Suppresses MPLS VPN PE-specific OSPF checks
- VRF-Lite CE processes routes as an ordinary OSPF speaker instead of expecting PE-side MPLS L3VPN semantics

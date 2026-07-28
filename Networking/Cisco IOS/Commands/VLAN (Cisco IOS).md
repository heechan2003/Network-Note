---
type: command
domain: networking
status: imported
---

# VLAN (Cisco IOS)

```text
show vlan brief
```

The output includes VLAN ID, name, status, and assigned access ports.

```text
VLAN 1 is the default VLAN on traditional Catalyst switches.
```

```text
VLANs 1002–1005 are legacy reserved/default VLANs on many Catalyst platforms.
VLAN IDs 0 and 4095 are reserved and cannot be configured as ordinary VLANs.
```

Exact reserved-VLAN behavior is platform-dependent.

```text
show vlan [options]
show interfaces trunk
show vtp status
show spanning-tree mst configuration
```

```text
! Interface or interface-range configuration mode
switchport mode access
switchport mode trunk
switchport mode dynamic {auto | desirable}
```

Dynamic modes require DTP support and should usually be replaced with an
explicit access or trunk mode. Available modes vary by platform.
 
```text
switchport voice vlan vlan-id
```

This assigns the voice VLAN advertised to a supported IP phone. Voice traffic
is normally tagged; ordinary access-VLAN traffic from an attached endpoint is
normally untagged.
 
```text
switchport access vlan vlan-id
```

This assigns an access VLAN to the interface; it does not necessarily create
the VLAN in the VLAN database.
 
```text
switchport trunk encapsulation dot1q
switchport trunk native vlan vlan-id
switchport trunk allowed vlan {vlan-list | add vlan-list | remove vlan-list | all | none}
```

The encapsulation command exists only on platforms that support a choice of
trunk encapsulation. `add` and `remove` modify the allowed list; they do not
create or delete VLANs. The default allowed list is all VLANs.

```text
! Global configuration mode
vlan vlan-id
interface vlan vlan-id
```

The first enters VLAN configuration mode. The second configures an SVI; the SVI
becoming operational also depends on platform and VLAN/port state.

```text
vtp version {1 | 2 | 3}
vtp mode {server | client | transparent | off} [vlan | mst]
vtp primary {vlan | mst}
vtp domain domain-name
vtp password password [hidden]
```

VTP syntax and support vary. VTP version 3 uses a primary server for changes;
`off` support is also platform/release-dependent. Treat VTP domain and password
configuration as operationally sensitive.

```text
! VLAN configuration mode
name vlan-name
```

```text
! Router subinterface configuration mode
encapsulation dot1Q vlan-id [native]
```

This applies 802.1Q tagging to a routed subinterface. At most one subinterface
on the physical interface should be configured as native.

![[Attachments/Networking/VLAN (Cisco IOS)/Exported image 20260724103134-0.png|interface GigabitEthernet00 ip address 192.168.1.6...]]

---
type: command
domain: networking
status: reviewed
concepts:
  - "[[Networking/Layer 2/Virtual LAN (VLAN)|VLANs]]"
  - "[[Networking/Layer 2/Dynamic Trunking Protocol (DTP)|trunk negotiation]]"
  - "[[Networking/Application/IP Phones and Voice VLANs|voice VLANs]]"
  - "[[Networking/Layer 2/VLAN Trunking Protocol (VTP)|VTP]]"
---

# VLAN (Cisco IOS)
Cisco IOS commands for VLANs, trunk negotiation, voice VLANs, and VTP.

## Verification
```text
# show vlan brief
```
The output includes VLAN ID, name, status, and assigned access ports.

VLAN 1 is the default VLAN on traditional Catalyst switches
VLANs 1002–1005 are legacy reserved/default VLANs on many Catalyst platforms
VLAN IDs 0 and 4095 are reserved and cannot be configured as ordinary VLANs
Exact reserved-VLAN behavior is platform-dependent

```text
# show vlan [<options>]
# show vlan id <vlan-id>
# show interfaces trunk
# show vtp status
```

## Switchports
### Mode
```text
(config-if)# switchport mode access
(config-if)# switchport mode trunk
(config-if)# switchport mode dynamic {auto | desirable}
```

Dynamic modes require DTP support and should usually be replaced with an
explicit access or trunk mode
- Administrative mode

### Voice VLAN
```text
(config-if)# switchport voice vlan <vlan-id>
```

This assigns the voice VLAN advertised to a supported IP phone
- Voice traffic is normally tagged
- ordinary access-VLAN traffic from an attached endpoint is normally untagged.

### Access VLAN
```text
(config-if)# switchport access vlan <vlan-id>
```

This assigns an access VLAN to the interface
- does not necessarily create the VLAN in the VLAN database
- If assigned VLAN is deleted, port remains assigned to the VLAN but is inactive until the VLAN is recreated

### Trunks
```text
(config-if)# switchport trunk encapsulation dot1q
(config-if)# switchport trunk native vlan <vlan-id>
(config-if)# switchport trunk allowed vlan {<vlan-list> | add <vlan-list> | remove <vlan-list> | all | none}
```

- `add` and `remove` modify the allowed list; they do not create or delete VLANs
- The default allowed list is all VLANs.

## VLAN Database
```text
(config)# vlan <vlan-id>
```

```text
(config-vlan)# name <vlan-name>
```

## SVIs
```text
(config)# interface vlan <vlan-id>
```

The SVI becoming operational also depends on platform and VLAN/port state.

## VTP
```text
# vtp primary {vlan | mst}
(config)# vtp version {1 | 2 | 3}
(config)# vtp mode {server | client | transparent | off} [vlan | mst]
(config)# vtp domain <domain-name>
(config)# vtp password <password> [hidden]
(config)# vtp pruning
```

- VTP version 3 uses a primary server for changes;
- `off` support is also platform/release-dependent
- Treat VTP domain and password configuration as operationally sensitive.

## Router-on-a-Stick
```text
(config)# interface <interface-name>.<sub-interface>
(config-subif)# encapsulation dot1Q <vlan-id> [native]
```

Applies 802.1Q tagging to a routed subinterface
- At most one subinterface on the physical interface should be configured as native

![[Attachments/Networking/VLAN (Cisco IOS)/Exported image 20260724103134-0.png|interface GigabitEthernet00 ip address 192.168.1.6...]]

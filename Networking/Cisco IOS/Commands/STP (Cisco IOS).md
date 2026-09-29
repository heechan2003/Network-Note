---
type: command
domain: networking
status: reviewed
concepts:
  - "[[Networking/Layer 2/Spanning Tree Protocol (STP)|STP]]"
  - "[[Networking/Layer 2/Rapid Spanning Tree Protocol (RSTP)|Rapid PVST+]]"
  - "[[Networking/Layer 2/Multiple Spanning Tree (MST)|MST]]"
  - "[[Networking/Layer 2/STP Toolkit|STP toolkit]]"
---

# STP (Cisco IOS)
Cisco IOS commands for STP, Rapid PVST+, MST, and STP toolkit features.

## Verification
```text
# show spanning-tree
# show spanning-tree vlan [<vlan-id>] [detail]
# show spanning-tree summary
# show spanning-tree inconsistentports
# show spanning-tree root
# show spanning-tree interface <interface-name> detail
```

**Flags**
```text
Root: Root port - best port toward the root
Desg: Desginated port for the segment
Altn: Alternate path to the root
Back: Backup port
FWD: Forwarding
BLK/Discarding: Not forwarding because of normal STP calc
BKN*: Broken/inconsitent rather than normally blocked
P2p: Point-to-point link, permits rapid transition
Edge: Edge/PortFast behavior
Bound(PVST): MST-to-PVST boundary
*ROOT_inc: Root Guard inconsistency
*LOOP_inc: Loop Guard inconsistency
*PVST_Inc / PVST Sim. inconsistent: PVST simulation inconsistency
```

## Root Selection
```text
(config)# spanning-tree vlan <vlan-list> root {primary | secondary}
(config)# spanning-tree vlan <vlan-list> priority <bridge-priority>
(config)# spanning-tree mst <instance-number> root {primary | secondary}
(config)# spanning-tree mst <instance-number> priority <bridge-priority>
```

- `root primary` chooses 24576 when that is sufficient or a value one 4096-step below the current root where possible
- `root secondary` commonly chooses 28672
- An explicit priority of 0 makes the switch highly preferred but does not guarantee it will win: a lower MAC address breaks a priority tie.

## Path Cost
```text
(config-if)# spanning-tree vlan <vlan-list> cost <cost>
(config-if)# spanning-tree vlan <vlan-list> port-priority <port-priority>
(config-if)# spanning-tree mst <instance-number> cost <cost>
(config-if)# spanning-tree mst <instance-number> port-priority <port-priority>
# show spanning-tree pathcost method
(config)# spanning-tree pathcost method long
```

## Rapid PVST+
```text
(config)# spanning-tree mode rapid-pvst
```

## Link Type
```text
(config-if)# spanning-tree link-type {point-to-point | shared}
```

RSTP normally infers point-to-point on a full-duplex link and shared on a half-duplex link; this command overrides the inference.

## MST
```text
# show spanning-tree mst
# show spanning-tree mst [<instance-number>]
# show spanning-tree mst interface <interface-name> detail
# show spanning-tree mst configuration [digest]
(config)# spanning-tree mode mst
(config)# spanning-tree mst configuration
```
MST-digest: fingerprint of instance-to-VLANs mapping used to verify region consistency

```text
(config-mst)# name <mst-name>
(config-mst)# revision <revision-number>
(config-mst)# instance <instance-number> vlan <vlan-list>
(config-mst)# show pending
(config-mst)# {exit | abort}
```

- Configure MST name, revision number, instance-to-VLANs mapping
- `show` uncommitted MST region configuration
- `exit | abort` applies or discards pending MST configuration, returns to global conf mode

## PortFast
```text
(config-if)# spanning-tree portfast
(config-if)# spanning-tree portfast trunk
(config-if)# spanning-tree portfast disable
```

- `spanning-tree portfast` enables PortFast on a nontrunking edge port
- `spanning-tree portfast trunk` is only for a trunk connected to a single edge device, not to another switch.

```text
(config)# spanning-tree portfast default
```

Enables PortFast by default on nontrunking ports

## BPDU Guard
```text
(config-if)# spanning-tree bpduguard enable
(config-if)# spanning-tree bpduguard disable
(config)# spanning-tree portfast edge bpduguard default
```

- Interface-level BPDU Guard protects interface unconditionally
- The global form applies BPDU Guard to PortFast-enabled ports
- An unexpected BPDU places such a port into an error-disabled state

## BPDU Filter
```text
(config-if)# spanning-tree bpdufilter enable
(config-if)# spanning-tree bpdufilter disable
(config)# spanning-tree portfast edge bpdufilter default
```

- Interface-level enable form suppresses sent BPDUs and ignores received BPDUs, which can create a Layer 2 loop
- global `spanning-tree portfast bpdufilter default` behavior is different: it initially sends some BPDUs and removes PortFast/BPDU filtering if a BPDU is received

## Root and Loop Guard
```text
(config-if)# spanning-tree guard root
(config-if)# spanning-tree guard loop
(config-if)# spanning-tree guard none
```

```text
(config)# spanning-tree loopguard default
```

Root Guard and Loop Guard are mutually exclusive on the same port
Root Guard prevents a port from becoming a root port after superior BPDUs arrive Loop Guard protects non-designated ports when expected BPDUs stop arriving

## UDLD
```text
# show udld neighbors
(config)# udld enable
(config)# udld aggressive
(config-if)# udld port [{aggressive | disable}]
```

unidirectional link detection configuration
- Normal mode, aggressive mode
- disable globally or per port
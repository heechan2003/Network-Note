---
type: command
domain: networking
status: imported
---

# STP (Cisco IOS)

```text
show spanning-tree
```

The output identifies the root bridge, the local bridge ID, timers, and each
interface's role, state, cost, port ID, and link type. `ROOT_Inc` indicates a
root-guard inconsistency; `LOOP_Inc` indicates a loop-guard inconsistency.

```text
show spanning-tree summary
```
 
```text
! Global configuration mode
spanning-tree vlan vlan-list root primary
spanning-tree vlan vlan-list root secondary
spanning-tree vlan vlan-list priority bridge-priority
```

On common Catalyst platforms, `root primary` chooses 24576 when that is
sufficient, or a value one 4096-step below the current root where possible.
`root secondary` commonly chooses 28672. An explicit priority of 0 makes the
switch highly preferred but does not guarantee it will win: a lower MAC address
breaks a priority tie.
 
```text
! Interface configuration mode
spanning-tree vlan vlan-list cost cost
spanning-tree portfast
spanning-tree portfast trunk
spanning-tree portfast disable
```

`spanning-tree portfast` enables PortFast on a nontrunking edge port.
`spanning-tree portfast trunk` is only for a trunk connected to a single
edge device, not to another switch.

```text
! Global configuration mode
spanning-tree portfast default
```

This enables PortFast by default on nontrunking ports. Verify platform-specific
syntax; newer IOS XE releases can show `edge` in equivalent commands.

```text
! Interface configuration mode
spanning-tree bpduguard enable
spanning-tree bpduguard disable
```

```text
! Global configuration mode
spanning-tree portfast bpduguard default
```

The global form applies BPDU Guard to PortFast-enabled ports. An unexpected
BPDU places such a port into an error-disabled state.

```text
! Interface configuration mode
spanning-tree bpdufilter enable
spanning-tree bpdufilter disable
```

The interface-level enable form suppresses sent BPDUs and ignores received
BPDUs, which can create a Layer 2 loop. The global
`spanning-tree portfast bpdufilter default` behavior is different: it initially
sends some BPDUs and removes PortFast/BPDU filtering if a BPDU is received.

```text
spanning-tree link-type {point-to-point | shared}
```

RSTP normally infers point-to-point on a full-duplex link and shared on a
half-duplex link; this command overrides the inference.
 
```text
spanning-tree guard root
spanning-tree guard loop
spanning-tree guard none
```

```text
! Global configuration mode
spanning-tree loopguard default
```

Root Guard and Loop Guard are mutually exclusive on the same port. Root Guard
prevents a port from becoming a root port after superior BPDUs arrive. Loop
Guard protects non-designated ports when expected BPDUs stop arriving.

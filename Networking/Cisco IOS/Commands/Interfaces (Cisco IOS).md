---
type: command
domain: networking
status: reviewed
---

# Interfaces (Cisco IOS)

```text
show ip interface brief: summarize IPv4 interface status and addressing
```

Columns include interface, IP address, assignment method, interface status, and
line-protocol status. `administratively down` means the interface is disabled
by configuration. Default administrative state varies by platform and interface
type; use `no shutdown` to enable an administratively disabled interface.
 
```text
show interfaces [interface-name]: show detailed interface information
```

```text
Runts: Ethernet frames smaller than the 64-byte minimum
```

```text
Giants: frames larger than the interface's accepted maximum; the threshold
depends on encapsulation, configured MTU, and platform
```

```text
CRC: frames that failed the CRC check (in the Ethernet FCS trailer)
```

```text
Frame: received frames with alignment or framing errors; exact counter meaning
varies by interface and platform
```

```text
Input errors: aggregate receive-error counter
```

```text
Output errors: Aggregate counter for transmission-side errors
```

```text
Reliability: IOS rolling reliability value (commonly shown out of 255); errors
can lower it. A cable, optics, or duplex problem is one possible cause.
```
 
```text
show interfaces status
```

```text
Interface
```

```text
Description / Name
```

```text
Status
```

```text
Vlan
```

```text
Duplex
```

```text
Speed
```

```text
Type
```
 
```text
! Global configuration mode
ip routing
interface interface-name
interface range interface-range
default interface interface-name
```

`ip routing` enables IPv4 routing on a multilayer switch when the platform
supports it. `interface range` enters configuration mode for multiple
interfaces. `default interface` resets an interface to platform defaults.

```text
interface loopback number
interface tunnel number
interface vlan vlan-id
```

These create or enter a loopback, tunnel, or switched virtual interface (SVI).

```text
! Tunnel-interface configuration mode
tunnel source {source-address | interface-name}
tunnel destination destination-address
```

Configure tunnel reachability deliberately. Learning the tunnel destination
through the tunnel itself can cause recursive-routing failures.
 
```text
! Interface configuration mode
ip address address mask
no shutdown
description description
speed {auto | supported-value}
duplex {auto | full | half}
no switchport
ip mtu bytes
```

Supported speeds, duplex settings, routed-port conversion, and MTU commands
vary by interface hardware and platform.

---
type: concept
domain: networking
status: reviewed
aliases:
  - DTP
  - DTP (Dynamic Trunking Protocol)
---

# Dynamic Trunking Protocol (DTP)
Cisco-proprietary protocol used on supported switch platforms to negotiate
whether a link operates as an access link or an 802.1Q trunk.
- Access Port or Trunk Port
- Statically configure access and trunk links when dynamic negotiation is not required
- Disable DTP with `switchport nonegotiate` where supported, especially toward non-Cisco devices and untrusted endpoints
- ISL is a legacy Cisco encapsulation and is not supported on many modern platforms; current trunks normally use IEEE 802.1Q

Cisco IOS commands: [[Networking/Cisco IOS/Commands/VLAN (Cisco IOS)#Mode|Switchport Mode (Cisco IOS)]]

## Dynamic Desirable
Actively attempts to form a trunk and typically succeeds with a peer in trunk,
dynamic desirable, or dynamic auto mode. An access/trunk mismatch can cause
connectivity or VLAN-isolation problems.

```text
switchport mode trunk
switchport nonegotiate
```

```text
switchport mode access
switchport nonegotiate
```

```text
switchport mode dynamic desirable
```

```text
switchport mode dynamic auto
```

Dynamic auto waits for the peer to initiate negotiation. Defaults and even DTP
support vary by switch model and software release.
 
**Static access:** An access port administratively assigned to one data VLAN.
 
```text
switchport nonegotiate
```

On platforms that support the command, this stops transmission of DTP
negotiation frames. The port's access or trunk mode must be configured
separately.

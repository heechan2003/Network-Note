---
type: concept
domain: networking
status: reviewed
aliases:
  - DTP
  - DTP (Dynamic Trunking Protocol)
commands:
  - "[[Networking/Cisco IOS/Commands/VLAN (Cisco IOS)#Mode|Switchport Mode (Cisco IOS)]]"
---

# Dynamic Trunking Protocol (DTP)
Cisco-proprietary protocol used on supported switch platforms to negotiate whether a link operates as access link or 802.1Q trunk
- Access Port or Trunk Port
- Statically configure access and trunk links when dynamic negotiation is not required
- Disable DTP with `switchport nonegotiate` where supported, especially toward non-Cisco devices and untrusted endpoints
- ISL is a legacy Cisco encapsulation and is not supported on many modern platforms; current trunks normally use IEEE 802.1Q

## Dynamic Desirable
Actively attempts to form a trunk and typically succeeds with a peer in trunk,
dynamic desirable, or dynamic auto mode
- access/trunk mismatch can cause connectivity or VLAN-isolation problems
- Static access: An access port administratively assigned to one data VLAN

```text
switchport mode trunk
```

```text
switchport mode access
```

```text
switchport mode dynamic desirable
```

```text
switchport mode dynamic auto
```
Dynamic auto waits for the peer to initiate negotiation

```text
switchport nonegotiate
```
Stops transmission of DTP negotiation frames
- port's access or trunk mode must be configured separately

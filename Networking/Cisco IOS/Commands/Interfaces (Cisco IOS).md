---
type: command
domain: networking
status: reviewed
---

# Interfaces (Cisco IOS)
## Verification
```text
# show ip interface brief
# show interfaces [<interface-name>] [switchport]
# show interfaces status
```

**Link States**
```text
up/up: Physical link and line protocol are operational
down/down: no physical link
adminstratively down/down: interface is shut down
up/down: Physical signal exists, but protocol is not operational
```

|Counter|Meaning|
|---|---|
|Runts|Ethernet frames smaller than the 64-byte minimum|
|Giants|Frames larger than the interface's accepted maximum; the threshold depends on encapsulation, configured MTU, and platform|
|CRC|Frames that failed the CRC check in the Ethernet FCS trailer|
|Frame|Received frames with alignment or framing errors; exact counter meaning varies by interface and platform|
|Input errors|Aggregate receive-error counter|
|Output errors|Aggregate counter for transmission-side errors|
|Reliability|IOS rolling reliability value, commonly shown out of 255; errors can lower it. A cable, optics, or duplex problem is one possible cause.|
## Layer 3 Switching
```text
(config)# ip routing
```

`ip routing` enables IPv4 routing on a multilayer switch when the platform
supports it.

## Selection
```text
(config)# interface <interface-name>
(config)# interface range <interface-range>
```

## Reset
```text
(config)# default interface <interface-name>
```

`default interface` resets an interface to platform defaults.

## Logical Interfaces
```text
(config)# interface loopback <loopback-number>
(config)# interface tunnel <tunnel-number>
(config)# interface vlan <vlan-id>
```

These commands create or enter a loopback, tunnel, or switched virtual interface (SVI)

## Tunnels
```text
(config-if)# tunnel source {<source-address> | <interface-name>}
(config-if)# tunnel destination <destination-address>
```

Configure tunnel reachability deliberately
- Learning the tunnel destination through the tunnel itself can cause recursive-routing failures

## Addressing and Link Settings
```text
(config-if)# ip address <address> <subnet-mask>
(config-if)# no shutdown
(config-if)# description <description>
(config-if)# speed {auto | <supported-value>}
(config-if)# duplex {auto | full | half}
(config-if)# no switchport
(config-if)# ip mtu <bytes>
```

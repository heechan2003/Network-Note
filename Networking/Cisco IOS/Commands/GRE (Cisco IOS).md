---
type: command
domain: networking
status: draft
sources:
  - https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/interface/command/ir-cr-book/ir-t1.html
  - https://www.cisco.com/c/en/us/support/docs/ip/generic-routing-encapsulation-gre/118361-technote-encapsulation-00.html
---

# GRE (Cisco IOS)
Cisco IOS commands for [[Networking/Virtualization/Generic Routing Encapsulation (GRE)|GRE]] tunnels.

## Verification
```text
# show interfaces tunnel <tunnel-number>
```

## Tunnel Interface
```text
(config)# interface tunnel <tunnel-number>
(config-if)# tunnel source {<ip-address> | <interface-name>}
(config-if)# tunnel destination <ip-address>
(config-if)# ip address <address> <mask>
```

## Tunnel Options
```text
(config-if)# keepalive [<seconds> [<retries>]]
(config-if)# tunnel key <key-number>
(config-if)# tunnel checksum
```
- `keepalive`: periodic GRE keepalives detect unidirectional or failed path
	- default: 10 seconds and 3 retries
- `tunnel key`: identifies traffic belonging to this tunnel when a router terminates multiple GRE tunnels / both ends must match
- `tunnel checksum`: adds a checksum to the outer GRE header; both ends must match

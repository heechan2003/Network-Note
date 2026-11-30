---
type: command
domain: networking
status: draft
sources:
  - https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/interface/command/ir-cr-book/ir-t1.html
  - https://www.cisco.com/c/en/us/support/docs/ip/generic-routing-encapsulation-gre/118361-technote-encapsulation-00.html
  - https://www.cisco.com/c/en/us/support/docs/ip/generic-routing-encapsulation-gre/25885-pmtud-ipfrag.html
concepts:
  - "[[Networking/Virtualization/Generic Routing Encapsulation (GRE)|GRE]]"
---

# GRE (Cisco IOS)

## Verification
```text
# show interfaces tunnel <tunnel-number>
```
`Tunnel protocol/transport`: shows tunnel mode
- `GRE/IP`: GRE encapsulation
	- with or without `tunnel protection ipsec profile`
- `IPSEC/IP`: VTI (`tunnel mode ipsec ipv4`)

## Tunnel Interface
```text
(config)# interface tunnel <tunnel-number>
(config-if)# tunnel source {<ip-address> | <interface-name>}
(config-if)# tunnel destination <ip-address>
(config-if)# ip address <address> <mask>
```
interface tunnel defaults to GRE over IPv4 (`tunnel mode gre ip`)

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

## Tunnel Bandwidth
```text
(config-if)# bandwidth <kbps>
```
- Set to underlay's usable rate: affects metrics and QoS only, not actual throughput

## Tunnel MTU
IP MTU or TCP MSS Clamping
```text
(config-if)# ip mtu <mtu-bytes>
(config-if)# ip tcp adjust-mss <mss-bytes>
```
- `ip tcp adjust-mss`: Set it 40 bytes below the tunnel IP MTU (20-byte IPv4 header + 20-byte TCP header)
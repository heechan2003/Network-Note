---
type: command
domain: networking
status: reviewed
concepts:
  - "[[Networking/Layer 3/Dynamic Host Configuration Protocol (DHCP)|DHCP]]"
---

# DHCP (Cisco IOS)
Cisco IOS commands for DHCP and DHCPv6 servers, relays, and clients.

## Verification
```text
# show ip dhcp binding
# show ipv6 dhcp pool
# show ipv6 dhcp binding
```

## Address Pools
```text
(config)# ip dhcp excluded-address <start-address> [<end-address>]
(config)# ip dhcp pool <pool-name>
(dhcp-config)# network <network-address> <subnet-mask>
(dhcp-config)# default-router <router-address>
(dhcp-config)# dns-server <server-address>
(dhcp-config)# domain-name <domain-name>
(dhcp-config)# lease {<days> [<hours> [<minutes>]] | infinite}
```
- `excluded-address`: keeps the range out of allocation, such as router and server addresses
- `network`: subnet assigned to clients
- `default-router`: default gateway handed to clients
- `lease`: lease time

![[Attachments/Networking/DHCP (Cisco IOS)/Exported image 20260724103202-0.png|R1configip dhcp excludedaddress 192.168.1.1 192.16...]]

## Relay
```text
(config-if)# ip helper-address <server-address>
```
relays selected UDP broadcasts, including DHCP/BOOTP, to the configured destination
- Does not by itself mean DHCP option 82
- IOS helper forwarding includes several UDP services by default unless the forwarded protocol list is changed

## Client Addressing
```text
(config-if)# ip address dhcp
```
configures the interface address using DHCP

## DHCPv6
### Server
```text
(config)# ipv6 dhcp pool <pool-name>
(config-dhcpv6)# address prefix <prefix>/<prefix-length>
(config-dhcpv6)# dns-server <server-address>
(config-dhcpv6)# domain-name <domain-name>
(config-if)# ipv6 dhcp server <pool-name>
```
- `address prefix`: prefix for stateful address assignment / pool without it acts as a stateless server, paired with the O flag from [[Networking/Cisco IOS/Commands/IPv6 (Cisco IOS)#Router Advertisement Flags|Router Advertisement Flags]]
- `ipv6 dhcp server`: serves the pool on the interface

### Relay
```text
(config-if)# ipv6 dhcp relay destination <server-address> [<interface-name>]
```
relays client DHCPv6 messages received on the interface to the server
- `<interface-name>`: required when the destination is a link-local or multicast address

### Client Addressing
```text
(config-if)# ipv6 address dhcp
```
configures the interface address using stateful DHCPv6

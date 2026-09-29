---
type: command
domain: networking
status: reviewed
concepts:
  - "[[Networking/Layer 3/Dynamic Host Configuration Protocol (DHCP)|DHCP]]"
---

# DHCP (Cisco IOS)
Cisco IOS commands for DHCP servers, relays, and clients.

## Bindings
- `# show ip dhcp binding`: show leases allocated by the local IOS DHCP server

## Excluded Addresses
- `(config)# ip dhcp excluded-address <start-address> [<end-address>]`: exclude an address range from allocation

## Address Pools
- `(config)# ip dhcp pool <pool-name>`: create a DHCP pool and enter DHCP pool configuration mode
- `(dhcp-config)# network <network-address> <subnet-mask>`: specify the subnet assigned to clients
- `(dhcp-config)# dns-server <server-address>`: specify a DNS server for clients
- `(dhcp-config)# domain-name <domain-name>`: specify the network domain name
- `(dhcp-config)# default-router <router-address>`: specify the default gateway
- `(dhcp-config)# lease {<days> [<hours> [<minutes>]] | infinite}`: specify the lease time

![[Attachments/Networking/DHCP (Cisco IOS)/Exported image 20260724103202-0.png|R1configip dhcp excludedaddress 192.168.1.1 192.16...]]

## Relay
- `(config-if)# ip helper-address <server-address>`: relay selected UDP broadcasts, including DHCP/BOOTP, to the configured destination

`ip helper-address` does not by itself mean "DHCP option 82." IOS helper
forwarding includes several UDP services by default unless the forwarded
protocol list is changed.

## Client Addressing
- `(config-if)# ip address dhcp`: configure the interface address using DHCP

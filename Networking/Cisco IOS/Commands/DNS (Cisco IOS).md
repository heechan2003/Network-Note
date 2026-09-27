---
type: command
domain: networking
status: reviewed
---

# DNS (Cisco IOS)
Cisco IOS commands for [[Networking/Application/Domain Name System (DNS)|DNS]].

## Host Cache
- `# sh hosts`: show cached name-to-address mappings

## DNS Server
- `(config)# ip dns server`: configure the device as a DNS server

## Name Resolution
- `(config)# ip host <hostname> <ip-address>`: configure a static hostname-to-address mapping
- `(config)# ip name-server <server-address>`: configure a recursive DNS server for device lookups
- `(config)# ip domain name <domain-name>`: configure the device's domain name

On classic IOS workflows, the hostname and domain name form the default RSA key
name and are commonly configured before `crypto key generate rsa`. Exact
requirements vary when a key label or newer key-management syntax is used.
- `(config)# ip domain-lookup`: enable the device to perform DNS queries

enabled by default

---
type: command
domain: networking
status: imported
---

# DHCP (Cisco IOS)

```text
show ip dhcp binding: show leases allocated by the local IOS DHCP server
```
 
// Global Configuration Mode  
ip dhcp excluded-address bottom-range-ip-addr top-range-ip-addr: Specify range of addresses that won't be given to DHCP clients
 
```text
ip dhcp pool pool-name: create a DHCP pool, enter dhcp configuration mode
```
 
// DHCP configuration Mode  
network network-addr netmask: specify subnet of addresses to be assigned to clients
 
```text
dns-server ip-addr: specify dns server that DHCP clients use
```
 
```text
domain-name network-name: domain name of network  
default-router ip-addr: specify default gateway  
lease {day hours minutes | infinite}: specify lease time
```
 ![[Attachments/Networking/DHCP (Cisco IOS)/Exported image 20260724103202-0.png|R1configip dhcp excludedaddress 192.168.1.1 192.16...]]  

```text
// Interface Configuration Mode  
ip helper-address <server-address>: relay selected UDP broadcasts, including
DHCP/BOOTP, to the configured destination
```

`ip helper-address` does not by itself mean "DHCP option 82." IOS helper
forwarding includes several UDP services by default unless the forwarded
protocol list is changed.
 
```text
ip address dhcp: configure ip address for interface using dhcp
```

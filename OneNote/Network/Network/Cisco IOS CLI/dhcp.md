```
sh ip dhcp binding: show configured dhcp binded user
```
 
// Global Configuration Mode  
ip dhcp excluded-address bottom-range-ip-addr top-range-ip-addr: Specify range of addresses that won't be given to DHCP clients
 
```
ip dhcp pool pool-name: create a DHCP pool, enter dhcp configuration mode
```
 
// DHCP configuration Mode  
network network-addr netmask: specify subnet of addresses to be assigned to clients
 
```
dns-server ip-addr: specify dns server that DHCP clients use
```
 
```
domain-name network-name: domain name of network  
default-router ip-addr: specify default gateway  
lease {day hours minutes | infinite}: specify lease time
```
 ![R1configip dhcp excludedaddress 192.168.1.1 192.16...](Exported%20image%2020260724103202-0.png)  

```
// Interface Configuration Mode  
ip helper-address ip-addr: configure ip address of the DHCP server at the helper address, DHCP option 82 / dhcp relay agent
```
 
```
ip address dhcp: configure ip address for interface using dhcp
```
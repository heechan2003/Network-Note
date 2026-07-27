---
type: concept
domain: networking
status: imported
---

# Teredo

Transition technology designed to give a device IPv6 connectivity even when its stuck on IPv4 network behind a NAT

- Port: UDP 3544
 ![[Attachments/Networking/Teredo/Exported image 20260724140541-0.jpeg|chalk_0902img3.jpg]]  

## Tunnel

Teredo encapsulates IPv6 packets inside IPv4 UDP datagrams. Allows modern IPv6 traffic to surf through old IPv4 routers
 
**Teredo Client:** End host  
**Teredo Server:** Public server that helps client perform to figure out its NAT type  
**Teredo Relay:** Router that receives the encapsulated UDP packets, strips IPv4 header, sends IPv6 packet to real IPv6 environment

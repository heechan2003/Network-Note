---
type: concept
domain: networking
status: reviewed
---

# Teredo

Legacy transition technology that tunnels IPv6 over UDP/IPv4 for a host behind
some kinds of NAT.

- Port: UDP 3544
 ![[Attachments/Networking/Teredo/Exported image 20260724140541-0.jpeg|chalk_0902img3.jpg]]  

## Tunnel

Teredo encapsulates IPv6 packets inside UDP/IPv4. Native IPv6 or an
operator-managed transition mechanism is preferable when available.
 
**Teredo Client:** End host  
**Teredo server:** Assists a client with address configuration and NAT discovery
**Teredo relay:** Forwards traffic between Teredo clients and native IPv6
networks

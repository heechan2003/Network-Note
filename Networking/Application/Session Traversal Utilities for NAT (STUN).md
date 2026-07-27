---
type: concept
domain: networking
status: imported
aliases:
  - STUN
  - Session Traversal Utilities for NAT
---

# Session Traversal Utilities for NAT (STUN)

Network mirror that allows device to ask the server on the internet of their public IP and Port

- Device behind a router only knows its internal, private IP address. However, to connect through UDP, host must know their public IP and port the router has assigned to that specific connection
- Most modern communications use WebRTC or SIP
 
Port: UDP 3478 (Default)  
Packet Types: Binding Request, Binding Success
 ![[Attachments/Networking/Session Traversal Utilities for NAT (STUN)/Exported image 20260724140538-0.jpeg|Definition of STUN PCMag]]

STUN doesn't always work  
Behind Symmetric NAT (Restrictive firewall). the router will change port for every destination making STUN useless

- TURN (Traversal Using Relays around NAT): TURN server acts as a middleman, passing all the data between two hosts (Expensive, slower but 100% workrate)

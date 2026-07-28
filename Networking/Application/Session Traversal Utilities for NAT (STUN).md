---
type: concept
domain: networking
status: reviewed
aliases:
  - STUN
  - Session Traversal Utilities for NAT
sources:
  - https://www.rfc-editor.org/rfc/rfc8489
  - https://www.rfc-editor.org/rfc/rfc8656
---

# Session Traversal Utilities for NAT (STUN)

STUN lets an endpoint learn the server-reflexive transport address that a STUN
server observes and perform connectivity checks. It is commonly used as part of
ICE for WebRTC and other real-time communications.

- A NAT can map an internal address/port to an external address/port; STUN
  Binding responses carry the observed mapping
- STUN is a tool used by protocols such as ICE, not a complete NAT-traversal
  solution by itself
 
Default ports: 3478 for UDP or TCP and 5349 for TLS or DTLS
Common messages: Binding Request and Binding Success Response
 ![[Attachments/Networking/Session Traversal Utilities for NAT (STUN)/Exported image 20260724140538-0.jpeg|Definition of STUN PCMag]]

STUN-derived mappings are not always reusable. With endpoint-dependent
("symmetric") NAT mapping, the external mapping can change for each
destination, so direct peer connectivity may fail.

- TURN allocates a relayed transport address on a server when a direct path is
  unavailable. Relaying adds bandwidth cost and latency and improves
  reachability, but cannot guarantee success through every firewall or outage.

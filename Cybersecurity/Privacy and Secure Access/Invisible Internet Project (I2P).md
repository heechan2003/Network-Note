---
type: concept
domain: cybersecurity
status: reviewed
aliases:
  - Invisible Internet Project
  - I2P
sources:
  - https://geti2p.net/en/docs/how/tech-intro
  - https://geti2p.net/en/docs/transport
---

# Invisible Internet Project (I2P)

I2P is a decentralized, message-oriented anonymity overlay designed primarily
for services and communication within I2P.

- Participants run I2P routers, but only selected routers act as floodfill
  network-database peers
- I2P is not designed around a default public exit role like Tor. Separately
  operated outproxies can provide clearnet access and have their own trust risks
- Current routers can use SSU2 over UDP and NTCP2 over TCP; describing I2P as
  UDP-only is outdated
- A new router needs time to learn peers and build useful tunnels
 
## Operation

### Garlic routing

Bundles multiple encrypted messages together and sends them through temporary unidirectional tunnels

- Outbound traffic takes a completely different path than inbound reply

![[Attachments/Cybersecurity/Invisible Internet Project (I2P)/Exported image 20260724140944-0.png|NetworkDbDHT Alice 1 2 Os Bob 3 4 Dave 5 6 Charlie...]]

### NetDB

Distributed network database whose indexed records are stored and served by
floodfill routers. The live count changes over time and should not be hard-coded.

**DHT (Distributed Hash Table):** A distributed lookup design in which
floodfill participants store portions of the network database; not every I2P
router is a floodfill router.
 
### I2P Tunnels

An I2P destination is identified by cryptographic destination data rather than
exposing the service's routable IP address. This improves network-location
privacy but does not guarantee anonymity against every endpoint, traffic-
analysis, software, or operational threat.

![[Attachments/Cybersecurity/Invisible Internet Project (I2P)/Exported image 20260724140945-1.png|12P Tunnels Outbound Tunnel Inbound Tunnel Gateway...]]

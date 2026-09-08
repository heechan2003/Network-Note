---
type: concept
domain: networking
status: draft
aliases:
  - Network Design
---

# Network Topologies
## Topology
| Topology             | Simplicity | Quality   | Availability |
| -------------------- | ---------- | --------- | ------------ |
| Hub-and-Spoke (Star) | Med        | Med       | Low          |
| Full-Mesh            | Very Low   | High      | Very High    |
| Partial-Mesh         | Low        | High      | High         |
| P2P (Point-to-Point) | Very High  | Very High | Very High    |
### Star
Several devices all connected to one central device
![[Attachments/Networking/Network Topologies/Exported image 20260724140759-0.png|Exported image]]

### Full Mesh
All devices connected to each other
![[Attachments/Networking/Network Topologies/Exported image 20260724140800-1.png|Y Y 7Y]]

### Partial Mesh
Some devices are connected, not all
![[Attachments/Networking/Network Topologies/Exported image 20260724140802-2.png|Exported image]]

### Hub and Spoke (Star) Topology
Hub and spoke is a star topology because every spoke has a connection to a
central hub, while the spokes do not have direct connections to one another
- Hub is the center of the star and each hub-to-spoke connection is one arm of the star
- The topology can describe physical connections or logical tunnels
- Spokes often use a default or summarized route toward the hub.
- legacy Frame Relay networks, DMVPN, cloud transit hubs
![[Attachments/Networking/Network Topologies/Exported image 20260724140803-3.png|Data Center Office A SERVICE PROVIDER Office C Lea...]]

### Redundant Internet Connections
![[Attachments/Networking/Network Topologies/Exported image 20260724103528-0.png|Customer Customer SERVICE SERVICE PROVIDER 1 PROVI...]]
- Often combined with dynamic routing for scalable failover and path selection

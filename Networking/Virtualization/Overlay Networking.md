---
type: concept
domain: networking
status: draft
aliases:
  - Overlay Network
  - Underlay Network
  - Overlay and Underlay Networks
---

# Overlay Networking
General pattern behind tunneling and network virtualization technologies
- Overlay networking addresses
	- forwarding limitations: data forwarding tied to physical paths
	- slow deployments: new tenant, isolated segment need VLAN, ACL, routing policy configuration on multiple devices
- QoS to prioritize traffic based on outer (underlay) or inner (overlay) packet headers
![[Overlay Networking-img-20260928-001539.png]]

**Independence**
Overlay and underlay change without affecting each other as long as underlay reachability between overlay endpoints is preserved

## Underlay
Physical (or physically-routed) network / Transport network
- only job is transportation / delivering packets from A to B
- Carries encapsulated overlay traffic as ordinary IP packets / unaware of overlay endpoints, segments, or policy
- Requires increased MTU due to encapsulation overhead

**Routing**
Typically Layer 3 routed (OSPF / IS-IS / BGP) / Layer 2 underlay is possible but STP blocks redundant links
- Only needs routes to tunnel endpoint addresses (usually loopbacks) / endpoint routes stay in the overlay, keeping the underlay routing table small and stable
- Point-to-point routed links
- Redundant links can be used with ECMP instead of being blocked
- Fast convergence: BFD for rapid failure detection, Fast Reroute (e.g. LFA) for pre-computed backup paths

## Overlay
Virtual network built on top of an underlay by encapsulating traffic between endpoints
- Provides the logical topology (Layer 2 / Layer 3) and addressing that applications and endpoints actually see

**Data Plane**
- Encapsulation / Decapsulation
	- Devices doing encapsulation/decapsulation are tunnel endpoints (e.g. VTEP (VXLAN), xTR (LISP), or tunnel edge)
- Overlay traffic is tagged with a segmentation identifier (e.g. VLAN ID, VXLAN VNI, MPLS label, VRF ID)

**Control Plane**
- Endpoint Discovery: learning underlay address of other tunnel endpoints
- Address Advertisement: Distributing MAC addresses and/or IP prefixes that exist within overlay network
- Policy Distribution: Pushing security policies, QoS markings, traffic engineering decisions to endpoints
- Ranges from simple flood-and-learn to advanced options (e.g. LISP's DNS-like EID-to-RLOC lookup or MP-BGP EVPN)

## Trade-offs
| Trade-off              | Explanation                                                                         |
| ---------------------- | ----------------------------------------------------------------------------------- |
| Decoupling             | Overlay and underlay are managed as separate concerns /  simplifies operations      |
| Agility                | New segments provisioned centrally without touching physical config                 |
| Complexity             | Two networks, two control planes, two failure domains to troubleshoot               |
| Overhead               | Encapsulation consumes CPU or ASIC resources and adds header bytes per packet       |
| Opaque troubleshooting | Traceroute from inside the overlay shows only the logical path not the physical one |
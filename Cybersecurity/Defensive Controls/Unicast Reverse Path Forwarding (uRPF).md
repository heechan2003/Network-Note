---
type: concept
domain: cybersecurity
status: draft
aliases:
  - uRPF
  - Unicast RPF
sources:
  - https://www.rfc-editor.org/rfc/rfc3704
commands:
  - "[[Networking/Cisco IOS/Commands/uRPF (Cisco IOS)|uRPF (Cisco IOS)]]"
---

# Unicast Reverse Path Forwarding (uRPF)
uRPF mitigates IP address spoofing by checking the source address of each ingress packet against the routing table and dropping packets whose source is not valid
- Enabled per interface and applied to ingress traffic
- Uses the same reverse-path test as the multicast RPF check
	- uRPF uses it to drop forged sources (multicast uses it to prevent loops)
- check is a lookup in the CEF forwarding table

## Modes
| Mode | Keyword | Packet is valid when | Typical placement |
|---|---|---|---|
| Strict | `rx` | The best route to the source points out the same interface the packet arrived on | Interfaces facing end-station subnets, where routing is symmetric |
| Loose | `any` | A route to the source exists through any interface | Uplinks and multihomed edges, where routing can be asymmetric |
- VRF mode behaves like loose mode but only considers interfaces in the ingress interface's VRF; mode support varies by platform

### Asymmetric Routing
Strict mode drops legitimate traffic when the forward and return paths differ: the packet arrives on one interface while the router's best route back to the source uses another
- Use strict only where a subnet has a single way in, and loose wherever traffic can arrive on more than one path

### Default Route
A source that matches only the default route fails the check in both modes, because a default route would otherwise make every source look valid
- The `allow-default` option accepts such sources when the legitimate return path really is the default route

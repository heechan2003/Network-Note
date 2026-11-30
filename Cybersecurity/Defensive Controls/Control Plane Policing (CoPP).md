---
type: concept
domain: cybersecurity
status: draft
aliases:
  - CoPP
commands:
  - "[[Networking/Cisco IOS/Commands/QoS (Cisco IOS)#Control Plane Policing|QoS (Cisco IOS) - Control Plane Policing]]"
---

# Control Plane Policing (CoPP)
CoPP protects a device's own control plane (CPU) by policing traffic destined to the device itself rather than transit traffic
- Built on [[Networking/Cisco IOS/Commands/QoS (Cisco IOS)|QoS MQC]]
- Excess traffic is policed (dropped or rate-limited) before it can starve the CPU, protecting routing protocols, management sessions, and other control-plane processes from being denied service
- Complements [[Cybersecurity/Defensive Controls/Access Control Lists (ACLs)|ACLs]] and iACLs: an iACL filters which traffic is allowed to reach the device at all, while CoPP rate-limits the traffic that is allowed through

## Deployment
Correct rates are unknown at first: rate set too low drops routing or management traffic causing the outage CoPP is meant to prevent
- Vital classes (routing, management): exceed and violate actions set to `transmit`
- Low-rate classes (ICMP, DHCP): violate action set to `drop` from the start
- `class-default`: small rate and monitored / should stay near empty so counters reveal unknown traffic
- After the baseline: set rates above the observed normal peak and change vital classes to `drop`

---
type: concept
domain: cybersecurity
status: draft
aliases:
  - CoPP
---

# Control Plane Policing (CoPP)
CoPP protects a device's own control plane (CPU) by policing traffic destined to the device itself, rather than transit traffic
- Built on QoS MQC
- Excess traffic is policed (dropped or rate-limited) before it can starve the CPU, protecting routing protocols, management sessions, and other control-plane processes from being denied service
- Complements ACLs and iACLs: an iACL filters which traffic is allowed to reach the device at all, while CoPP rate-limits the traffic that is allowed through

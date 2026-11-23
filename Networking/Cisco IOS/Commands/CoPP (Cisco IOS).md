---
type: command
domain: networking
status: draft
concepts:
  - "[[Cybersecurity/Defensive Controls/Control Plane Policing (CoPP)|Control Plane Policing]]"
---

# CoPP (Cisco IOS)

## Verification
```text
# show policy-map control-plane
# show policy-map control-plane input class <class-map-name>
```
Per-class conformed, exceeded, and violated counters / with `transmit` actions they show what a drop policy would discard

## Configuration
```text
(config)# class-map <class-map-name>
(config-cmap)# match access-group {<acl-number> | name <acl-name>}
(config)# policy-map <policy-map-name>
(config-pmap)# class <class-map-name>
(config-pmap-c)# police <bps> conform-action <action> exceed-action <action> [violate-action <action>]
(config)# control-plane
(config-cp)# service-policy input <policy-map-name>
```
- `class-map` reuses the same QoS MQC classification syntax
	- ACL match is the most common way to select control-plane-destined traffic
- `police` conform/exceed/violate actions are typically `transmit` or `drop`
- `control-plane` is a fixed pseudo-interface: the policy applies to traffic destined to the device's own CPU, not a physical or logical interface
- `class-default` catches unmatched traffic including Layer 2 protocols (CDP, STP) that IP ACLs cannot classify

---
type: concept
domain: networking
status: draft
aliases:
  - SSO
  - Nonstop Forwarding (NSF)
  - NSF
  - Graceful Restart
  - Nonstop Routing (NSR)
  - NSR
sources:
  - https://www.cisco.com/c/en/us/td/docs/routers/ios-xe/high-availability/high-availability.pdf
  - https://www.cisco.com/c/en/us/td/docs/routers/ios-xe/ip-routing/b-ip-routing/m_iro-nsr-ospf-0.html
  - https://www.cisco.com/c/en/us/td/docs/routers/ios-xe/ip-routing/b-ip-routing/m_irg-nsf-awareness.html
---

# Stateful Switchover (SSO)
One active, one hot standby that takes over when the active fails without reloading the device
- Redundancy mode for a device with two route processors (RPs) or supervisors
- Used wherever one logical device has two control plane instances: dual-supervisor chassis, switch stacks, StackWise Virtual
- The active RP synchronizes the startup and running configuration and the state of SSO-aware features to the standby
- On switchover line cards do not reset and interfaces stay up
- Routing protocol state is not synchronized: new active RP must rebuild its adjacencies and routes
	- SSO without NSF: Layer 3 forwarding stops until routing protocols reconverge
![[Stateful Switchover (SSO)-img-20261122-223053.png]]

## Nonstop Forwarding (NSF)
Keeps forwarding packets with the existing FIB (CEF tables) while new active RP rebuilds routing information
- Works with SSO: SSO keeps the interfaces up, NSF keeps forwarding on them
- Gap: routing protocol sessions die with the old active RP
	- neighbors declare the adjacency down and remove routes through the device / traffic stops arriving even though NSF keeps forwarding
- Graceful restart or NSR closes the gap

## Routing Protocol Recovery
### Graceful Restart (GR)
Routing protocol extension: the restarting router asks its neighbors to keep the adjacency and its routes while it rebuilds them

**NSF-capable**
Restarting router with dual RPs
- keeps forwarding through the switchover, re-forms adjacencies, and relearns routes from neighbors

**NSF-aware (GR helper)**
neighbor that keeps the adjacency and routes during the restart and resends its routes
- needs no dual RPs or SSO
- Neighbor that is not NSF-aware resets the adjacency, so the switchover still disrupts traffic

### Nonstop Routing (NSR)
The active RP continuously checkpoints routing protocol state, including adjacencies, to the standby RP
- The new active RP continues the existing sessions / neighbors are usually unaware of the switchover
- No neighbor support needed / costs CPU and memory for constant state synchronization
- Still relies on SSO and NSF to keep interfaces up and forwarding

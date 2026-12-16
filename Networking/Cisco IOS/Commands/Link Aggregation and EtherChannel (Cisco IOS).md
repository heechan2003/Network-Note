---
type: command
domain: networking
status: reviewed
concepts:
  - "[[Networking/Layer 2/Link Aggregation and EtherChannel|link aggregation and EtherChannel]]"
---

# Link Aggregation and EtherChannel (Cisco IOS)

## Verification
```text
# show etherchannel load-balance
# show etherchannel summary
# show etherchannel port-channel
# show etherchannel detail
# show etherchannel <group-number> port
# show interfaces port-channel <group-number>
```

**Flags**
```text
P: bundled member
R: Layer 3
S: Layer 2
U: in use
M: logical Port-Channel not in use because minimum-links requirement not met
D: down
s: suspended
I: stand-alone/not-bundled
u: unsuitable for bundling
H: LACP hot standby: ready to replace active member but not forwarding in the bundle
```

```text
# show {lacp | pagp} <group-number> neighbor
# show {lacp | pagp} internal
# show {lacp | pagp} <group-number> counters
```
EtherChannel partner, actor details, LACPDU/PAgPDU counters

## Load Balancing
```text
(config)# port-channel load-balance <hash-method>
- {dst | src | src-dst}-{ip | mac | port | mixed-ip-port}
```

Example hash inputs include source, destination, or combined MAC/IP addresses;
supported methods vary by platform. Hashing normally keeps a flow on one member
and does not split a single flow across every link.

## Port Channels
```text
(config)# interface port-channel <group-number>
```

## Member Interfaces
```text
(config-if)# channel-group <group-number> mode {active | passive | desirable | auto | on}
(config-if)# channel-protocol {lacp | pagp}
```

```text
(config-if)# port-channel min-links <link-count>
```
Configure minimum members needed to keep Port-channel active: Default is 1

**PAgP**
uses `desirable`/`auto`:
![[Attachments/Networking/Link Aggregation and EtherChannel (Cisco IOS)/Exported image 20260724103144-0.png|auto auto no EtherChannel desirable auto EtherChan...]]
```text
(config-if)# channel-group <group-number> mode {desirable | auto} [{silent | non-silent}]
```
PAgP silent or non-silent setting

**LACP**
uses `active`/`passive`:
![[Attachments/Networking/Link Aggregation and EtherChannel (Cisco IOS)/Exported image 20260724103145-1.png|passive passive no EtherChannel active passive Eth...]]
```text
# show lacp sys-id
(config-if)# lacp rate fast
(config-if)# lacp max-bundle <max-links>
(config)# lacp system-priority <priority-number>
(config-if)# lacp port-priority <priority-number>
```
fast LACP interval timing on member interface
limit max LACP members in Port-Channel: Default 8
Set LACP system priority
Set LACP port priority

**Static**
`channel-group ... mode on` creates a static EtherChannel without negotiation.
LACP uses `active`/`passive`; PAgP uses `desirable`/`auto`. Protocol support,
member limits, and hashing options vary by platform.



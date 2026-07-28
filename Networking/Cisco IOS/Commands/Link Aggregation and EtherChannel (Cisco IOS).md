---
type: command
domain: networking
status: imported
---

# Link Aggregation and EtherChannel (Cisco IOS)

```text
show etherchannel load-balance
show etherchannel summary
show etherchannel port-channel
```

Common summary flags include `P` (bundled), `R` (Layer 3), `S` (Layer 2),
`U` (in use), `D` (down), and `s` (suspended). Flags vary by release.

```text
! Global configuration mode
port-channel load-balance hash-method
```

Example hash inputs include source, destination, or combined MAC/IP addresses;
supported methods vary by platform. Hashing normally keeps a flow on one member
and does not split a single flow across every link.
 
```text
! Global configuration mode
interface port-channel group-id

! Member-interface or interface-range configuration mode
channel-group group-id mode {active | passive | desirable | auto | on}
channel-protocol {lacp | pagp}
```
 
PAgP uses `desirable`/`auto`:

![[Attachments/Networking/Link Aggregation and EtherChannel (Cisco IOS)/Exported image 20260724103144-0.png|auto auto no EtherChannel desirable auto EtherChan...]]

LACP uses `active`/`passive`:

![[Attachments/Networking/Link Aggregation and EtherChannel (Cisco IOS)/Exported image 20260724103145-1.png|passive passive no EtherChannel active passive Eth...]]

`channel-group ... mode on` creates a static EtherChannel without negotiation.
LACP uses `active`/`passive`; PAgP uses `desirable`/`auto`. Protocol support,
member limits, and hashing options vary by platform.

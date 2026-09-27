---
type: concept
domain: networking
status: reviewed
aliases:
  - VTP
  - VTP (VLAN Trunking Protocol)
---

# VLAN Trunking Protocol (VTP)
VTP is a Cisco-proprietary protocol that distributes supported VLAN or MST
database changes within a configured VTP domain. Because an unexpected database update can have broad impact, many networks use VTP transparent/off mode or VTP version 3 with an explicitly selected primary server.
- All Switches must be configured with same VTP domain name, VTP version
- Clients accept newer valid advertisements for the configured domain and database; revision behavior differs by VTP version

**VTP Pruning**
Enabled for VTP domain, dynamically suppresses flooded, multicast, unknown unicast traffic for VLANs that have no downstream need
- Downstream switch sends VTP Join message upstream indicating which VLANs it needs / If no answer, the upstream switch prunes the VLANs

Cisco IOS commands: [[Networking/Cisco IOS/Commands/VLAN (Cisco IOS)#VTP|VTP (Cisco IOS)]]

## Mode
### VTP Servers
VTP server mode / add, modify, delete VLANs
- On common Cisco IOS/IOS XE platforms, the VLAN database is stored in `vlan.dat` in flash; storage details vary by platform and VTP version
 
### VTP Clients
VTP client mode / can't add, modify, delete VLANs
- Synchronize supported databases from valid advertisements with a newer revision
- If mode is changed, the existing VLAN database is retained
- Older VTP versions can learn a domain name when none is configured; do not rely on this behavior as a secure deployment method
 
### VTP Transparent
Doesn't participate in VTP domains (does not sync in VLAN database)
- Forwarding behavior depends on VTP version; transparent switches do not apply received VLAN database updates to their local database
- Also can configure VLANs
 
## VTP 3
- Improved password handling
- Can interoperate with older versions for supported features, but a VTPv3 domain requires deliberate migration planning
 
### Mode
- server: participates in VTP. in v3, only primary server can modify the database
- client: Receives/synchronize VTP info, can't create VLANs
- transparent: does not synchronize its own VLAN database, but can forward VTP advertisements
- off: VTP disabled, doesn't participate

### VLAN Feature
VTPv3 supports separate VLAN and MST databases.
 
**VLAN**
normal VLAN  
extended VLAN: VLAN 1006 - 4094
private VLAN
RSPAN VLAN: Remote SPAN
 
**MST**  
region configuration
name
revision
instance-to-VLAN mapping

## VTP Message
![[VLAN Trunking Protocol (VTP)-img-20260805-113606.png]]
### Summary Advertisement
Database Header / Version Check
- Sent every 300 Seconds and when VLAN database changes
- Contains VTP domain, revision number, timestamp, digest and number of subset advertisements that follow

### Subset Advertisement
Database Contents, Contains actual VLAN records: VLAN ID, name, type, status
- Contain complete relevant VLAN database
- Multiple subset messages required for databases that does not fit in one message

### Advertisement Request
Database download request / Sent when switch needs VLAN information after
- Receiving higher revision number
- Restart
- Changing VTP domain
- Missing part of a sequence
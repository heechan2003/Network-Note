---
type: concept
domain: networking
status: imported
aliases:
  - VTP
  - VTP (VLAN Trunking Protocol)
---

# VLAN Trunking Protocol (VTP)

Configure VLANs on a central VTP server switch, other switches will synchronize VLAN database to the server

- All Switches must be configured with same VTP domain name, VTP version
- VTP server will forward latest advertisement (revision number) to VTP transparent/clients
 
## Mode

### VTP Servers

VTP server mode / add, modify, delete VLANs

- Stores database in non-volatile RAM (NVRAM)
 
### VTP Clients

VTP client mode / can't add, modify, delete VLANs

- Synchronize their VLAN database to the server with higest revision number
- Switch with no VTP domain will join VTP domain name from VTP advertisement
 
### VTP Transparent

Doesn't participate in VTP domains (does not sync in VLAN database)

- Forward VTP advertisements in the same domain
- Also can configure VLANs
 
## VTP 3

- Improved password handling
- Compatible with VTPv2
 
### Mode

- server: participates in VTP. in v3, only primary server can modify the database
- client: Receives/synchronize VTP info, can't create VLANs
- transparent: does not synchronize its own VLAN database, but can forward VTP advertisements
- off: VTP disabled, doesn't participate
 
### VLAN Feature

Separate database for VLAN, MST, UNKNOWN
 
**VLAN**  
normal VLAN  
extended VLAN: VLAN 1006 - 4094  
private VLAN  
RSPAN VLAN: Remote span
 
**MST**  
region configuration  
name  
revision  
instance-to-VLAN mapping

---
type: concept
domain: networking
status: reviewed
aliases:
  - SNMP
  - Simple Network Management Protocol
  - SNMPv2
  - SNMPv3
commands:
  - "[[Networking/Cisco IOS/Commands/SNMP (Cisco IOS)|SNMP (Cisco IOS)]]"
sources:
  - "https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/snmp/configuration/xe-17-x/snmp-xe-17-book/nm-snmp-cfg-snmp-support.html"
  - "https://www.rfc-editor.org/rfc/rfc3415.html"
---

# Simple Network Management Protocol (SNMP)
Devices monitoring protocol running on application layer

## SNMP Components
![[Attachments/Networking/Simple Network Management Protocol (SNMP)/Exported image 20260724140609-1.png|NMS SRV1 SNMP Application SNMP Manager SNMP Messag...]] 
### Network Management Station (NMS)
Device managing the managed devices
- SNMP server
- Ask Managed devices for information about their current status
- Tell Managed devices to change aspects of their configuration
 
SNMP Application: Software on NMS that interacts with managed devices
- Receives notifications, sends request, configuration change etc

SNMP Manager: Provides interface for the network admin to interact with
- Display alerts, statistics, charts, etc
 
### Managed Device
Devices managed by SNMP / routers, switches
- Notify NMS of events
 
SNMP agent: Software that interacts with an SNMP manager
Management Information Base (MIB): Formal schema that defines managed objects and their object identifiers
- Each variable identified with OID (Object ID)
- Interface status , traffic throughput, CPU usage, temperature, etc
 
### OID (Object ID)
SNMP objects organized in a hierarchical structure for identification
![[Simple Network Management Protocol (SNMP)-img-20260921-225803.png]]

## SNMP Messages
Agents commonly listen for requests on UDP 161
Managers commonly listen for Trap and Inform notifications on UDP 162
![[Attachments/Networking/Simple Network Management Protocol (SNMP)/Exported image 20260724140612-3.png|Message Class Description Messages Messages sent b...]]
- Inform: acknowledged by manager with response PDU
- Trap: Set once never acknowledged

## SNMP Versions
SNMPv1 and SNMPv2c are similar / SNMPv3 keeps the same components and messages but replaces the security model
- SNMPv1 and SNMPv2c authenticate with a community string sent in plain text
- SNMPv2c added GetBulk, Inform, 64-bit counters, and improved error handling
- SNMPv3 replaces community strings with usernames and adds optional authentication and encryption
- SNMPv3 views restrict which MIB objects each group can read or write

### SNMPv3 Security Levels
| Security Level | Authentication | Encryption |
|---|---|---|
| noAuthNoPriv | Username match only | None |
| authNoPriv | HMAC-SHA or HMAC-MD5 | None |
| authPriv | HMAC-SHA or HMAC-MD5 | AES or DES |

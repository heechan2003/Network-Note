# Simple Network Management Protocol

![The IP address of GO1 is now 203.0.113.530. SW1 G0...](Exported%20image%2020260724140607-0.png)  

## SNMP Components

![NMS SRV1 SNMP Application SNMP Manager SNMP Messag...](Exported%20image%2020260724140609-1.png)  

### Managed Device

Devices managed by SNMP / routers, switches

- Notify NMS of events
 
**SNMP Agent:** SNMP software that ineracts with SNMP manager on NMS  
**Management information Base (MIB):** Structure that contains the variables that are managed by SNMP

- Each variable identified with OID (Object ID)
- Interface status , traffic throughput, CPU usage, temperature, etc
 
### OID (Object ID)

SNMP objects organized in a hierarchical structure

![1.3.6.1.2 .1.1. 5 iso identified dod internet mgmt...](Exported%20image%2020260724140610-2.png)  

### Network Management Station (NMS)

Device managing the managed devices

- SNMP server
- Ask Managed devices for information about their current status
- Tell Managed devices to change aspects of their configuration
 
**SNMP Application:** Software on NMS that interacts with managed devices

- Receives notifications, sends request, configuration change etc

**SNMP Manager:** Provides interface for the network admin to interact with

- Display alerts, statistics, charts, etc
 
### SNMP Versions

|   |   |
|---|---|
|SNMPv1|original version|
|SNMPv2c|Allows NMS to retrieve large amounts of info in a single request|
|SNMPv3|Secure version, supports strong encryption and authentication|
 
## SNMP Messages

SNMP Agent UDP 161 / SNMP Mangaer UDP 162

![Message Class Description Messages Messages sent b...](Exported%20image%2020260724140612-3.png)

- GetNext, GetBulk requests to discover more possible variables
- Trap unreliable notification from agent, inform is acknowledged with a response message
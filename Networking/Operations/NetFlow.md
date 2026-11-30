---
type: concept
domain: networking
status: reviewed
commands:
  - "[[Networking/Cisco IOS/Commands/NetFlow (Cisco IOS)|NetFlow (Cisco IOS)]]"
---

# NetFlow
Cisco-developed flow-telemetry technology that exports metadata about traffic
observed by network devices
 
**Classic NetFlow**
Original/Traditional Netflow: Fixed unidirectional flow seven-field key:
- Source IP addr
- Dest IP addr
- Source Port
- Dest Port
- Layer 3 Protocol
- Type of Service (ToS)
- Input interface

**Flexible NetFlow (FNF)**
replaces this fixed key with user-defined records:
- any combination of match (key) and collect (non-key) fields, chosen per record rather than fixed by the protocol
- Jitter / Packet Loss / Transport Event Packet Loss / Round Trip Time

| Component     | Role                                                                              |
| ------------- | --------------------------------------------------------------------------------- |
| Flow Record   | Defines the flow: match (key) fields and collect (non-key) fields                 |
| Flow Exporter | Sends cached flow data to a collector (destination, transport, export protocol)   |
| Flow Monitor  | Binds a record and exporters, owns the flow cache, and is applied to an interface |
| Flow Sampler  | Monitors only a subset of packets / less CPU and memory but lower accuracy        |
- Record, exporter, and monitor are required / sampler is optional

## Variants
| Variant    | Origin        | Characteristics                             |
| ---------- | ------------- | ------------------------------------------- |
| NetFlow v5 | Cisco         | Fixed format, widely deployed, common       |
| NetFlow v9 | Cisco         | Template-based, flexible/extensible records |
| IPFIX      | IETF Standard | Evolved from NetFlow v9; open standard      |
xFlow: Informal umbrella term for all flow variants
 
## Architecture

| Role                 | Function                                                                                 |
| -------------------- | ---------------------------------------------------------------------------------------- |
| Exporter             | Network device that generates and exports flow records from its cache                    |
| Collector            | A server or service that receives, stores, and pre-processes records from many exporters |
| Analysis Application | Processes stored records into reports, dashboards, alerts and visualization              |

### Process
1. Flow detected
2. cache record created or updated
3. active/inactive timeout or another export condition occurs
4. record exported
5. analysis application processes it
 
## Flow Enrichment
Correlates each flow with contextual metadata
- Transform raw network telemetry into something meaningful profiling normal vs abnormal behavior

| Enrichment Source       | Added Metadata                                           |
| ----------------------- | -------------------------------------------------------- |
| DNS / Reverse DNS       | Hostnames instead of raw IPs                             |
| GeoIP                   | Country, city, lat/long for each endpoint                |
| SNMP / Device Inventory | Device names, interface names, link speeds, roles        |
| BGP / Routing Tables    | Origin ASN, Next-hop, prefix, entry/exit point           |
| Cloud Metadata          | Account, VPN/VNet, Region, AZ, instance ID, gateway Type |
| K8s context             | Cluster, namespace, service name, workload               |
| Threat Intelligence     | Known-bad IPs/ASNs, indicators of compromise             |
| Custom business tags    | Business unit, customer, cost center, environment label  |

## Cisco Performance Monitor
Extension of Flexible NetFlow (FNF)
![[NetFlow-img-20260922-000124.png]]

| Item          | Function                                                                              |
| ------------- | ------------------------------------------------------------------------------------- |
| Flow Record   | type performance monitor: configure metrics to be collected                           |
| Flow Exporter | configure export server destination and metrics                                       |
| Flow Monitor  | type performance monitor: Binds Flow Record and Flow Exporter and owns the flow cache |
| Class-map     | define traffic to be monitored                                                        |
| Policy-map    | type performance monitor: where class maps are added                                  |
| Interface     | policy-map added to the interface                                                     |

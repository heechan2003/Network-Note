---
type: concept
domain: networking
status: imported
---

# NetFlow

Cisco-developed protocol that records metadata about IP traffic flows traversing network devices
 
**Flow** defined as a undirectional stream of packets sharing at minimum

- Source IP addr
- Dest IP addr
- Source Port
- Dest Port
- Layer 3 Protocol
- Type of Service (ToS)
 
## Variants

|   |   |   |
|---|---|---|
|NetFlow v5|Cisco|Fixed format, widely deployed, common|
|NetFlow v9|Cisco|Template-based, flexible/extensible records|
|IPFIX|IETF Standard|Evolved from NetFlow v9; open standard|

xFlow: Informal umbrella term for all flow variants
 
## Architecture

1. Exporter: network device that generates and exports flow records from its cache
2. Collector: A server / service that recieves, stores, and pre-processes records from many exporters
3. Analysis Application: Processes stored records into reports, dashboards, alerts and visualization
 
Flow Detected \> Record created in device cache \> flow expires (timeout or FIN/RST) \> record exported to collector \> analysis app queries the data
 
## Flow Enrichment

Correlates each flow with contextual metadata

- Transform raw network telemetry into something meaningful profiling normal vs abnormal behavior

|   |   |
|---|---|
|Source|Metadata|
|DNS / Reverse DNS|Hostnames instead of raw IPs|
|GeoIP|Country, city, lat/long for each endpoint|
|SNMP / Device Inventory|Device names, interface names, link speeds, roles|
|BGP / Routing Tables|Origin ASN, Next-hop, prefix, entry/exit point|
|Cloud Metadata|Account, VPN/VNet, Region, AZ, instance ID, gateway Type|
|K8s context|Cluster, namespace, service name, workload|
|Threat Intelligence|Known-bad IPs/ASNs, indicators of compromise|
|Custom business tags|Business unit, customer, cost center, environment label|
 
## Core Use Cases

Top Talker / Top destination Identification: Who is generating most traffic  
Application Traffic Profiling: Understanding which apps consume bandwith and network impact  
Peering Optimization: Making data driven interconnection decisions  
Congestion Troubleshooting: Narrowing problems to specific interfaces or segments  
Baselining & Anomaly detection: Establishing normal then flag deviations  
Unauthorized Traffic Detection: Spotting WAN traffic that shouldn't exist  
DDoS detection: Identifying volumetric attacks via sudden flow/byte surges  
QoS validation: Confirming traffic is being classified and prioritized correctly
 
## Behavioral Analysis

### Baseline Establishment

Baseline built across mutiple demensions

- Temporal Patterns: Traffic volume by hour-of-day, day-of-week, and seasonal cycles
- Per-host profiles: Typical destinations, port usage, byte transferred, session counts
- Per-application profiles: Expected Protocols, destination ASNs, geographic spread
- Per-subnet / VLAN patterns: Normal east-west vs nort-south ratios
- Protocol Distribution: Expected mix of TCP/UDP/ICMP and port distributions
 
### Anomaly Indicators

|   |   |
|---|---|
|New Destination IP/ASN|Data exfiltration, C2 communication|
|Sudden Spike in outbound bytes from a single host|Exfiltration or Compromise|
|Traffic to unusual geographic regions|Policy violation or Compromise|
|Unusual Port usage|Tunneling, evasion|
|High flow count with low bytes per flow|Scanning or Reconnaissance|
|Connections at unusual Hours|Automated Malware, Unauthorized Access|
|Spike in ICMP|Ping Sweeps, Tunneling|
|Asymmetric Traffic (high out, low in)|Data exfiltration|
|Internal Host-to-Host connection|Lateral Movement|
|Sudden appearance of encryted traffic|C2 over TLS|
 
### Behavioral Profiling Techniques

Host Profiling: Build fingerprint for each internal host

- Set of destination IP/Ports it normally contacts
- Typical Session duration
- Byte Volumes Ranges per time window
- Protocol Mix
 
Peer Group Analysis: Group hosts by role (e.g. web servers, workstations). Compare each host's behavior to its peer group
 
Beaconing Detection: Look for periodic, regular-interval connections to same destination
 
DNS behavior Analysis: Flag hosts making unusually high volumes of DNS queries, querying domains with high entropy, resolving domains not seen elsewhere on the network
 
### Flow Based Threat Hunting Queries

Useful Analytic queries to run regularly

- Long-Duration Flows
- High Fan-out: Single source contacting many destinations in a short window
- High Fan-In: Many sources hitting a single destination (DDoS, Brute Force)
- Low-and-slow exfiltration: Small but consistent outbound byte volums over long periods
- Protocol Anomalies: Unexpected Protocol/Port Combinations (SSH on 443, DNS on 80)
- Internal-Only hosts making external connections: Servers that shoudl never talk to the interntet
- Traffic to known-bad ASNs or IP ranges: requires threat intelligence enrichment
- After-hours traffic: Flows outside of business hours from user workstations

---
type: reference
domain: networking
status: draft
aliases:
  - ENCOR Cheat Sheet
---

# ENCOR 350-401 Cheat Sheet
Facts to memorize for ENCOR v1.2 multiple-choice questions, using Cisco IOS defaults. Controller and automation topics come first. Wireless, hardware/software switching mechanisms, and 802.1X/MAB/WebAuth were removed in v1.2.

## SD-WAN
| Component (old name) | Plane         | Job                                               |
| -------------------- | ------------- | ------------------------------------------------- |
| Validator (vBond)    | Orchestration | Authenticates new devices, NAT traversal          |
| Controller (vSmart)  | Control       | OMP to every edge, policy, IPsec key distribution |
| Manager (vManage)    | Management    | GUI, templates, REST API / NETCONF to devices     |
| WAN Edge             | Data          | IPsec tunnels, BFD, user traffic                  |
- OMP: edge ↔ Controller only, inside DTLS or TLS / carries prefixes, TLOCs, service routes, keys
- TLOC = system IP + color + encapsulation / next hop of OMP routes
- BFD on every tunnel: liveness, loss, latency, jitter / feeds application-aware routing
- Policy: control = routes and topology / data = packets / localized = QoS and ACLs on the device
- VPN 0 = transport / VPN 512 = out-of-band management

## SD-Access, LISP, and VXLAN
| Role                       | Job                                                                   |
| -------------------------- | --------------------------------------------------------------------- |
| Control plane node         | LISP map server and resolver / maps endpoint (EID) to location (RLOC) |
| Edge node                  | Registers endpoints, VXLAN encapsulation, anycast gateway             |
| Border node                | Connects the fabric to outside networks                               |
| Intermediate node          | Underlay IP routing only                                              |
| LISP ITR / ETR             | Resolves and encapsulates / decapsulates and registers its EIDs       |
| LISP map server / resolver | Learns mappings from ETRs / takes requests from ITRs                  |
| LISP PITR / PETR           | Non-LISP traffic into LISP / LISP traffic out to non-LISP             |
- Planes: control = LISP / data = VXLAN / policy = TrustSec / management = Catalyst Center
- Macro-segmentation = virtual network (VRF) / micro-segmentation = SGT (16 bits)
- VXLAN: MAC-in-UDP, 24-bit VNI (~16 million), 50 bytes overhead, endpoints are VTEPs

## Catalyst Center
| Area      | Contains                                                       |
| --------- | -------------------------------------------------------------- |
| Design    | Site hierarchy, network settings, IP pools, software images    |
| Policy    | Group-based and IP-based access control, application QoS       |
| Provision | Assign devices to sites, push configuration, PnP, build fabric |
| Assurance | Health scores (1–10), issues, Path Trace, AI analytics         |
- APIs: northbound = Intent (REST) / southbound = devices (CLI, SNMP, NETCONF) / eastbound = events / westbound = ITSM, IPAM
- Token: POST with Basic auth, then `X-Auth-Token` / async calls return 202 + task ID
- SD-WAN Manager API: `j_security_check` on port 8443, then `JSESSIONID` cookie + `X-XSRF-TOKEN`

## NETCONF, RESTCONF, and YANG
| Feature          | NETCONF                  | RESTCONF                                                |
| ---------------- | ------------------------ | ------------------------------------------------------- |
| Transport        | SSH, TCP 830             | HTTPS, TCP 443                                          |
| Encoding         | XML                      | JSON or XML                                             |
| Enable           | `(config)# netconf-yang` | `(config)# restconf`, `(config)# ip http secure-server` |
| Read             | `get`, `get-config`      | GET                                                     |
| Create / replace | `edit-config`            | POST / PUT                                              |
| Merge / delete   | `edit-config`            | PATCH / DELETE                                          |
- `get-config` = configuration only / `get` = configuration + state
- URI: `/restconf/data/<module>:<container>/<list>=<key>` / media type `application/yang-data+json`
- YANG models the data: container (group), list (keyed entries), leaf (one value), leaf-list (many values)

## REST APIs
| Code | Meaning                   | Code | Error                      |
| ---- | ------------------------- | ---- | -------------------------- |
| 200  | OK                        | 400  | Bad Request (syntax)       |
| 201  | Created                   | 401  | Unauthorized (credentials) |
| 202  | Accepted (async)          | 403  | Forbidden (not permitted)  |
| 204  | No Content (success)      | 404  | Not Found                  |
| 409  | Conflict (already exists) | 500  | Internal Server Error      |
- `Content-Type` = format sent / `Accept` = format wanted
- Basic = Base64, not encrypted / token = expires / OAuth 2.0 = delegated access / JWT = signed, not encrypted

## JSON and Python
- Valid JSON: double quotes, no trailing comma, no comments, lowercase `true`, `false`, `null`
- `{}` = object = `dict` / `[]` = array = `list` / `null` = `None`
- `json.loads` = string → Python / `json.dumps` = Python → string / without `s` = file
- `range(1, 5)` = 1–4 / first index 0, last `-1` / `input()` returns a string

## EEM
- `(config)# event manager applet <name>` → one `event` → `action` lines, sorted as text (`10.0` before `2.0`)
- Events: `syslog`, `cli`, `timer` (watchdog repeats, countdown once, cron), `track`, `snmp`, `none` (manual)
- First CLI action is `enable` / `sync no skip yes` blocks the typed command / `$_cli_result` = last output

## Configuration Management Tools
| Tool      | Agent                         | Model | Language and units           | Approach    | Transport    |
| --------- | ----------------------------- | ----- | ---------------------------- | ----------- | ------------ |
| Ansible   | **Agentless**                 | Push  | YAML playbooks               | Procedural  | SSH (TCP 22) |
| Puppet    | Agent (Bolt = agentless)      | Pull  | Puppet DSL manifests         | Declarative | TCP 8140     |
| Chef      | Agent                         | Pull  | Ruby recipes, cookbooks      | Procedural  | TCP 443      |
| SaltStack | Minion (Salt SSH = agentless) | Push  | YAML states, grains, pillars | Declarative | ZeroMQ       |

## QoS
- DSCP (6 bits): EF = 46 (voice), AFxy = 8x + 2y (higher y dropped first), CSx = 8x / CoS = 3 bits in the 802.1Q tag
- Policing = drops or re-marks, in or out / shaping = buffers, out only, adds delay
- CBWFQ = `bandwidth`, minimum guarantee / LLQ = `priority`, strict priority / both act only during congestion
- WRED = random early drops, avoids TCP global synchronization / class-map default = `match-all` / NBAR = classifies by application

## Security
| Feature   | RADIUS                                  | TACACS+                                 |
| --------- | --------------------------------------- | --------------------------------------- |
| Transport | UDP 1812 / 1813                         | TCP 49                                  |
| Encrypts  | Password only                           | Whole payload                           |
| Functions | Authentication + authorization combined | All separate, per-command authorization |
- AAA tries the next method only if the server does not answer / `login` = line password, `login local` = local users
- Passwords: type 5 = MD5, 7 = reversible, 8 = SHA-256, 9 = scrypt
- Umbrella = DNS layer / Secure Network Analytics = NetFlow anomalies / Secure Endpoint = host malware / Talos = threat intelligence / ISE = identity policy
- NGFW = stateful firewall + application control, IPS, URL filtering, malware protection
- TrustSec: classify (SGT) → propagate (inline, SXP) → enforce (SGACL) / MACsec = 802.1AE, hop-by-hop Layer 2 encryption
- ACL `deny` in a CoPP class = not matched by that class, not dropped

## First Hop Redundancy
| Feature      | HSRPv1         | HSRPv2         | VRRP           | GLBP           |
| ------------ | -------------- | -------------- | -------------- | -------------- |
| Multicast    | 224.0.0.2      | 224.0.0.102    | 224.0.0.18     | 224.0.0.102    |
| Virtual MAC  | 0000.0C07.ACxx | 0000.0C9F.Fxxx | 0000.5E00.01xx | 0007.B400.xxyy |
| Hello / hold | 3 s / 10 s     | 3 s / 10 s     | 1 s / ~3 s     | 3 s / 10 s     |
| Preemption   | Off            | Off            | On             | Off            |
- Default priority 100, highest wins, then highest IP / MAC group number is hex / GLBP: AVG assigns up to 4 AVFs

## Routing and Switching
- AD: connected 0, static 1, eBGP 20, EIGRP 90, OSPF 110, EIGRP external 170, iBGP 200
- Hello / hold: OSPF 10 / 40 s (must match), EIGRP 5 / 15 s, BGP 60 / 180 s
- LSA: 1 router, 2 DR, 3 ABR (other areas), 4 ABR (path to ASBR), 5 ASBR (external), 7 NSSA external
- Stub blocks LSA 4, 5 / totally stubby also blocks 3 / NSSA = stub + type 7
- OSPF DR: highest priority (0 = never), then RID, no preemption / stuck in EXSTART = MTU mismatch
- EIGRP feasible successor: its reported distance < feasible distance / `variance` = unequal-cost
- BGP: weight (high) → local preference (high) → local origin → AS_PATH (short) → origin → MED (low) → eBGP → IGP metric (low) → oldest → RID (low)
- STP: lowest bridge ID wins, default priority 32768, steps of 4096 / hello 2 s, forward delay 15 s, max age 20 s / root guard blocks superior BPDUs / BPDU guard err-disables the port
- No trunk: DTP auto + auto / no bundle: LACP passive + passive, PAgP auto + auto, `on` with anything but `on`

## Multicast
- IGMPv2 = leave, querier election (lowest IP) / IGMPv3 = source filtering, needed for SSM (232.0.0.0/8, no RP)
- PIM dense = flood and prune / sparse = join toward the RP / bidir = shared tree only
- RPF = accept only on the interface back to the source / RP discovery: static, Auto-RP, BSR / MSDP = shares sources between RPs

## Services and Monitoring
- Syslog 0–7: emergencies, alerts, critical, errors, warnings, notifications, informational, debugging
- NTP stratum 1 = next to the reference clock, 16 = unsynchronized / PTP = IEEE 1588, sub-microsecond
- NAT: inside local = private address, inside global = public address / `overload` = PAT
- SSO = synchronized standby supervisor / NSF = keeps forwarding during switchover
- Hypervisor: type 1 = bare metal / type 2 = on a host OS
- NetFlow: record + exporter → monitor → interface / SPAN = local, RSPAN = VLAN, ERSPAN = GRE
- `(config-if)# vrf forwarding <vrf-name>` removes the interface IP / GRE adds 24 bytes

## Ports and Protocol Numbers
- TCP: SSH 22, Telnet 23, BGP 179, MSDP 639
- UDP: NTP 123, SNMP 161 / 162 (traps), IKE 500, syslog 514, HSRP 1985, LISP 4341 (data) / 4342 (control), NAT-T 4500, VXLAN 4789
- IP: GRE 47, ESP 50, AH 51, EIGRP 88, OSPF 89, PIM 103, VRRP 112

## Exam Topic Notes
Notes covering each ENCOR v1.2 exam topic, listed once under the topic they mainly serve. Cisco IOS command notes are reached through each concept note's `commands` property; a command note is listed here only when it is the sole coverage of a topic.

### 1.0 Architecture
- 1.1.a Enterprise design: [[Networking/Fundamentals/LAN Architecture|LAN Architecture]], [[Cloud/Cloud Computing|Cloud Computing]]
- 1.1.b High availability: [[Networking/Layer 3/First Hop Redundancy Protocols|First Hop Redundancy Protocols]] (also 3.3.c), [[Networking/Fundamentals/Stateful Switchover (SSO)|Stateful Switchover (SSO)]]
- 1.2 Catalyst SD-WAN: [[Networking/Layer 3/Software-Defined WAN (SD-WAN)|SD-WAN]] (also 6.4)
- 1.3 SD-Access: [[Networking/Layer 3/Software-Defined Access (SD-Access)|SD-Access]]
- 1.4 QoS: [[Networking/Operations/Quality of Service (QoS)|Quality of Service (QoS)]]

### 2.0 Virtualization
- 2.1 Device virtualization: [[Foundations/Virtualization/Virtual Machine|Virtual Machine]] (hypervisor types), [[Networking/Virtualization/Virtual Switching|Virtual Switching]]
- 2.2 Data path virtualization: [[Networking/Layer 3/Virtual Routing and Forwarding (VRF)|VRF]], [[Networking/Virtualization/Generic Routing Encapsulation (GRE)|GRE]], [[Cybersecurity/Privacy and Secure Access/IPsec|IPsec]]
- 2.3 Network virtualization: [[Networking/Virtualization/Overlay Networking|Overlay Networking]], [[Networking/Virtualization/Locator ID Separation Protocol (LISP)|LISP]], [[Networking/Virtualization/Virtual Extensible LAN (VXLAN)|VXLAN]]

### 3.0 Infrastructure
- 3.1.a Trunking: [[Networking/Layer 2/Virtual LAN (VLAN)|VLAN]], [[Networking/Layer 2/Dynamic Trunking Protocol (DTP)|DTP]]
- 3.1.b EtherChannel: [[Networking/Layer 2/Link Aggregation and EtherChannel|Link Aggregation and EtherChannel]]
- 3.1.c Spanning tree: [[Networking/Layer 2/Spanning Tree Protocol (STP)|STP]], [[Networking/Layer 2/Rapid Spanning Tree Protocol (RSTP)|RSTP]], [[Networking/Layer 2/Multiple Spanning Tree (MST)|MST]], [[Networking/Layer 2/STP Toolkit|STP Toolkit]]
- 3.2.a Routing concepts: [[Networking/Layer 3/Routing Fundamentals|Routing Fundamentals]], [[Networking/Layer 3/Enhanced Interior Gateway Routing Protocol (EIGRP)|EIGRP]]
- 3.2.b OSPF: [[Networking/Layer 3/Open Shortest Path First (OSPF)|OSPF]]
- 3.2.c eBGP: [[Networking/Layer 3/Border Gateway Protocol (BGP)|BGP]]
- 3.2.d PBR: [[Networking/Layer 3/Policy Based Routing (PBR)|Policy Based Routing (PBR)]]
- 3.3.a NTP and PTP: [[Networking/Application/Clock Synchronization|Clock Synchronization]]
- 3.3.b NAT/PAT: [[Networking/Layer 3/Network Address Translation (NAT)|NAT]]
- 3.3.d Multicast: [[Networking/Layer 3/Multicast|Multicast]]

### 4.0 Network Assurance
- 4.1 Diagnostics: [[Networking/Tools/ping|ping]], [[Networking/Tools/traceroute|traceroute]], [[Networking/Cisco IOS/Commands/Debugging (Cisco IOS)|Debugging (Cisco IOS)]], [[Networking/Operations/Simple Network Management Protocol (SNMP)|SNMP]], [[Networking/Operations/Syslog|Syslog]]
- 4.2 Flexible NetFlow: [[Networking/Operations/NetFlow|NetFlow]]
- 4.3 SPAN/RSPAN/ERSPAN: [[Networking/Operations/Switch Port Analyzer (SPAN)|SPAN]]
- 4.4 IP SLA: [[Networking/Operations/IP SLA|IP SLA]]
- 4.5 Catalyst Center: [[Networking/Operations/Cisco Catalyst Center|Cisco Catalyst Center]] (also 6.4–6.5)
- 4.6 NETCONF and RESTCONF: [[Automation/Network Programmability/NETCONF and RESTCONF|NETCONF and RESTCONF]]

### 5.0 Security
- 5.1.a Lines and local users: [[Networking/Cisco IOS/Commands/Remote Access Lines (Cisco IOS)|Remote Access Lines (Cisco IOS)]], [[Networking/Cisco IOS/Commands/Passwords (Cisco IOS)|Passwords (Cisco IOS)]]
- 5.1.b AAA: [[Cybersecurity/Identity and Access/Authentication Servers|Authentication Servers]]
- 5.2.a ACLs: [[Cybersecurity/Defensive Controls/Access Control Lists (ACLs)|Access Control Lists (ACLs)]]
- 5.2.b CoPP: [[Cybersecurity/Defensive Controls/Control Plane Policing (CoPP)|Control Plane Policing (CoPP)]]
- 5.3 REST API security: [[Automation/Network Programmability/REST API|REST API]] (also 6.5)
- 5.4.a–b Threat defense and endpoint security: [[Cybersecurity/Defensive Controls/Network Security Design|Network Security Design]]
- 5.4.c Next-generation firewall: [[Cybersecurity/Defensive Controls/Firewalls|Firewalls]]
- 5.4.d TrustSec and MACsec: [[Cybersecurity/Identity and Access/Cisco TrustSec|Cisco TrustSec]], [[Cybersecurity/Privacy and Secure Access/MACsec|MACsec]]

### 6.0 Automation and Artificial Intelligence
- 6.0 AI: [[Automation/Artificial Intelligence/Artificial Intelligence and Machine Learning|Artificial Intelligence and Machine Learning]]
- 6.1 Python: [[Automation/Network Programmability/Python|Python]]
- 6.2 JSON: [[Foundations/Computing Concepts/Data Serialization|Data Serialization]]
- 6.3 YANG: [[Automation/Network Programmability/YANG|YANG]]
- 6.4 Controller APIs: [[Networking/Fundamentals/Software-Defined Networking (SDN)|Software-Defined Networking (SDN)]] (northbound and southbound interfaces)
- 6.6 EEM: [[Automation/Network Programmability/Embedded Event Manager (EEM)|Embedded Event Manager (EEM)]]
- 6.7 Agent vs. agentless: [[Automation/Infrastructure Automation/Infrastructure as Code (IaC)|Infrastructure as Code (IaC)]], [[Automation/Infrastructure Automation/Ansible|Ansible]]

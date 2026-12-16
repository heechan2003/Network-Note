---
type: reference
domain: networking
status: draft
aliases:
  - ENCOR Cheat Sheet
---

# ENCOR 350-401 Cheat Sheet
Facts to memorize for ENCOR v1.2 multiple-choice questions, using Cisco IOS defaults, then the commands for the lab questions. Controller and automation topics come first. Wireless, hardware/software switching mechanisms, and 802.1X/MAB/WebAuth were removed in v1.2.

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

## Lab Commands
One row per task, commands in typing order. "or" marks an alternative. After a lab, run `# write memory` (`wr`) on every device you changed.

### Trunks and EtherChannel
| Task                     | Commands |
| ------------------------ | -------- |
| Static trunk, DTP off    | `(config-if)# switchport trunk encapsulation dot1q`<br>`(config-if)# switchport mode trunk`<br>`(config-if)# switchport nonegotiate` |
| Negotiated trunk (DTP)   | `(config-if)# switchport mode dynamic desirable` |
| Native and allowed VLANs | `(config-if)# switchport trunk native vlan <vlan-id>`<br>`(config-if)# switchport trunk allowed vlan [add] <vlan-list>` |
| LACP or PAgP bundle      | `(config-if)# channel-group <group-number> mode active`<br>or `(config-if)# channel-group <group-number> mode desirable` |
- `nonegotiate` is refused while the port is dynamic, and the far end must be `mode trunk` too / skip the `encapsulation` line if the switch rejects it
- The far end can use the answering mode: `auto` (DTP, PAgP) or `passive` (LACP) / without `add`, the old VLAN list is replaced
- Check: `# show interfaces trunk`, `# show etherchannel summary`

### Spanning Tree
| Task                      | Commands |
| ------------------------- | -------- |
| Rapid PVST+ and its root  | `(config)# spanning-tree mode rapid-pvst`<br>`(config)# spanning-tree vlan <vlan-list> root primary`<br>or `(config)# spanning-tree vlan <vlan-list> root secondary` |
| MST region and its root   | `(config)# spanning-tree mst configuration`<br>`(config-mst)# name <mst-name>`<br>`(config-mst)# revision <revision-number>`<br>`(config-mst)# instance <instance-number> vlan <vlan-list>`<br>`(config)# spanning-tree mode mst`<br>`(config)# spanning-tree mst <instance-number> root primary` |
| Choose a VLAN's uplink    | `(config-if)# spanning-tree vlan <vlan-list> cost <cost>`<br>or `(config-if)# spanning-tree vlan <vlan-list> port-priority <port-priority>` |
| 32-bit port costs         | `(config)# spanning-tree pathcost method long` |
| Block a rival root        | `(config-if)# spanning-tree guard root` |
| One PC port               | `(config-if)# spanning-tree portfast`<br>`(config-if)# spanning-tree bpduguard enable` |
| Every PC port             | `(config)# spanning-tree portfast default`<br>`(config)# spanning-tree portfast [edge] bpduguard default` |
| Reopen err-disabled ports | `(config)# errdisable recovery cause bpduguard`<br>`(config)# errdisable recovery interval <seconds>` |
- Uplink: `cost` on the switch with the blocked port, or `port-priority` (default 128) on the switch nearer the root / lower wins
- Must match on every switch: cost method, and MST name, revision, and VLAN map
- Check: `# show spanning-tree vlan <vlan-id>`, `# show spanning-tree mst configuration`, `# show errdisable recovery`

### OSPF
| Task                                   | Commands |
| -------------------------------------- | -------- |
| Interface in an area                   | `(config-router)# network <address> <wildcard-mask> area <area-id>`<br>or `(config-if)# ip ospf <process-id> area <area-id>` |
| No DR election                         | `(config-if)# ip ospf network point-to-point` |
| Always or never the DR                 | `(config-if)# ip ospf priority 255`<br>or `(config-if)# ip ospf priority 0` |
| Summarize or hide an area (ABR)        | `(config-router)# area <area-id> range <network> <mask> [not-advertise]` |
| Keep a route out of other areas (ABR)  | `(config-router)# area <area-id> filter-list prefix <prefix-list-name> out` |
| Keep a route out of this routing table | `(config-router)# distribute-list prefix <prefix-list-name> in` |
| Default route for every router         | `(config-router)# default-information originate [always]` |
| MD5 on a link                          | `(config-if)# ip ospf authentication message-digest`<br>`(config-if)# ip ospf message-digest-key <key-id> md5 <key>` |
| OSPFv3 for IPv6                        | `(config)# ipv6 unicast-routing`<br>`(config)# router ospfv3 <process-id>`<br>`(config-router)# address-family ipv6 unicast`<br>`(config-if)# ospfv3 <process-id> ipv6 area <area-id>` |
- Both ends: network type, MD5 key and key ID / after a priority change, run `# clear ip ospf process` on the current DR
- `network` takes a wildcard mask, `range` a subnet mask / `range` and `filter-list` name the area the routes come from / `always` = even without a default route of its own
- Check: `# show ip ospf neighbor`, `# show ip route ospf`, `# show ospfv3 neighbor`

### eBGP
| Task                          | Commands |
| ----------------------------- | -------- |
| Neighbor and network          | `(config)# router bgp <local-as>`<br>`(config-router)# neighbor <neighbor-address> remote-as <remote-as>`<br>`(config-router)# network <network> mask <mask>` |
| IPv6 neighbor                 | `(config-router)# neighbor <ipv6-address> remote-as <remote-as>`<br>`(config-router)# address-family ipv6`<br>`(config-router-af)# neighbor <ipv6-address> activate`<br>`(config-router-af)# network <ipv6-prefix>/<prefix-length>` |
| Send one summary              | `(config-router)# aggregate-address <network> <mask> summary-only` |
| Send only certain networks    | `(config)# ip prefix-list <prefix-list-name> permit <prefix>/<prefix-length>`<br>`(config-router)# neighbor <neighbor-address> prefix-list <prefix-list-name> out` |
| Change attributes             | `(config)# route-map <route-map-name> permit 10`<br>`(config-route-map)# match ip address prefix-list <prefix-list-name>`<br>`(config-route-map)# set <attribute> <value>`<br>`(config)# route-map <route-map-name> permit 20`<br>`(config-router)# neighbor <neighbor-address> route-map <route-map-name> out` |
| Steer traffic out (`in`)      | `(config-route-map)# set local-preference <value>`<br>or `(config-route-map)# set weight <value>` |
| Steer traffic in (`out`)      | `(config-route-map)# set metric <med>`<br>or `(config-route-map)# set as-path prepend <local-as> <local-as>` |
| Sites that share an AS number | `(config-router)# neighbor <neighbor-address> allowas-in`<br>or `(config-router-af)# neighbor <neighbor-address> as-override` |
- Hidden deny at the end: the empty `permit 20` passes all other routes / same job in a prefix list: `permit 0.0.0.0/0 le 32`
- MED: two links to the same AS, set on both / prepend: different ASes / `allowas-in` on each site, `as-override` on the provider under `address-family ipv4 vrf`
- `network` must match the routing table exactly / apply a new policy with `# clear ip bgp * soft`
- Check: `# show ip bgp summary`, `# show ip bgp neighbors <neighbor-address> advertised-routes`

### VRF, GRE, and IPsec
| Task                          | Commands |
| ----------------------------- | -------- |
| VRF                           | `(config)# vrf definition <vrf-name>`<br>`(config-vrf)# address-family ipv4`<br>`(config-if)# vrf forwarding <vrf-name>` |
| GRE tunnel in the VRF         | `(config)# interface tunnel <tunnel-number>`<br>`(config-if)# vrf forwarding <vrf-name>`<br>`(config-if)# ip address <address> <mask>`<br>`(config-if)# tunnel source <interface-name>`<br>`(config-if)# tunnel destination <peer-address>` |
| Route through the tunnel      | `(config)# ip route vrf <vrf-name> <network> <mask> tunnel <tunnel-number>` |
| IKE policy and key (phase 1)  | `(config)# crypto isakmp policy <priority>`<br>`(config-isakmp)# encryption aes 256`<br>`(config-isakmp)# hash sha256`<br>`(config-isakmp)# authentication pre-share`<br>`(config-isakmp)# group 14`<br>`(config)# crypto isakmp key <key> address <peer-address>` |
| Transform set (phase 2)       | `(config)# crypto ipsec transform-set <transform-set-name> esp-aes 256 esp-sha256-hmac`<br>`(cfg-crypto-trans)# mode transport` |
| Protect the tunnel            | `(config)# crypto ipsec profile <profile-name>`<br>`(ipsec-profile)# set transform-set <transform-set-name>`<br>`(config-if)# tunnel protection ipsec profile <profile-name>` |
- Mirror it on the other router / tunnel destination = the peer's physical address / a VRF made with `ip vrf` needs `ip vrf forwarding`
- Without GRE (VTI): `mode tunnel` in the transform set, and `(config-if)# tunnel mode ipsec ipv4`
- Check: `# show crypto isakmp sa` (`QM_IDLE` = up), `# show crypto ipsec sa`, `# ping vrf <vrf-name> <destination-address>`

### NAT and First Hop Redundancy
| Task                           | Commands |
| ------------------------------ | -------- |
| Share the router's address     | `(config-if)# ip nat inside`<br>`(config-if)# ip nat outside`<br>`(config)# access-list <acl-number> permit <network> <wildcard-mask>`<br>`(config)# ip nat inside source list <acl-number> interface <interface-name> overload` |
| Share a pool                   | `(config)# ip nat pool <pool-name> <start-address> <end-address> netmask <mask>`<br>`(config)# ip nat inside source list <acl-number> pool <pool-name> overload` |
| Port forwarding                | `(config)# ip nat inside source static tcp <inside-local-address> <local-port> <inside-global-address> <global-port>` |
| HSRP                           | `(config-if)# standby <group-number> ip <virtual-ip-address>`<br>`(config-if)# standby <group-number> priority <priority>`<br>`(config-if)# standby <group-number> preempt [delay minimum <seconds>]` |
| HSRP version, timers, password | `(config-if)# standby version 2`<br>`(config-if)# standby <group-number> timers <hello-interval> <hold-interval>`<br>`(config-if)# standby <group-number> authentication md5 key-string <key>` |
| HSRP follows a link            | `(config)# track <track-number> interface <interface-name> line-protocol`<br>`(config-if)# standby <group-number> track <track-number> decrement <priority-value>` |
- Every NAT row needs the inside and outside interfaces / pool without `overload` = one public address per host / one-to-one static NAT: leave out `tcp` and the ports
- Group number on every `standby` line except `version` / VRRP: same lines with `vrrp`, but `timers advertise <seconds>`
- Check: `# show ip nat translations`, `# show standby`, `# show vrrp`

### Monitoring
| Task                       | Commands |
| -------------------------- | -------- |
| Flow record                | `(config)# flow record <record-name>`<br>`(config-flow-record)# match ipv4 source address`<br>`(config-flow-record)# match ipv4 destination address`<br>`(config-flow-record)# collect counter packets` |
| Flow exporter              | `(config)# flow exporter <exporter-name>`<br>`(config-flow-exporter)# destination <collector-address>`<br>`(config-flow-exporter)# source <interface-name>`<br>`(config-flow-exporter)# transport udp <port-number>` |
| Flow monitor               | `(config)# flow monitor <monitor-name>`<br>`(config-flow-monitor)# record <record-name>`<br>`(config-flow-monitor)# exporter <exporter-name>`<br>`(config-if)# ip flow monitor <monitor-name> input` |
| SPAN                       | `(config)# monitor session <session-number> source interface <interface-name> both`<br>`(config)# monitor session <session-number> destination interface <interface-name>` |
| RSPAN, every switch        | `(config)# vlan <vlan-id>`<br>`(config-vlan)# remote-span` |
| RSPAN, source switch       | `(config)# monitor session <session-number> source interface <interface-name>`<br>`(config)# monitor session <session-number> destination remote vlan <vlan-id>` |
| RSPAN, analyzer switch     | `(config)# monitor session <session-number> source remote vlan <vlan-id>`<br>`(config)# monitor session <session-number> destination interface <interface-name>` |
| IP SLA probe               | `(config)# ip sla <operation-number>`<br>`(config-ip-sla)# icmp-echo <destination-address>`<br>`(config-ip-sla-echo)# frequency <seconds>`<br>`(config)# ip sla schedule <operation-number> life forever start-time now` |
| Route that needs the probe | `(config)# track <track-number> ip sla <operation-number> reachability`<br>`(config)# ip route <network> <mask> <next-hop-address> track <track-number>` |
| Record who changed what    | `(config)# archive`<br>`(config-archive)# log config`<br>`(config-archive-log-cfg)# logging enable`<br>`(config-archive-log-cfg)# notify syslog` |
| React to a log message     | `(config)# event manager applet <applet-name>`<br>`(config-applet)# event syslog pattern "<text>"`<br>`(config-applet)# action 1.0 cli command "enable"`<br>`(config-applet)# action 2.0 cli command "<command>"`<br>`(config-applet)# action 3.0 syslog msg "<message>"` |
- NetFlow in both directions = one `input` line and one `output` line / SPAN direction: `rx`, `tx`, or `both` / the RSPAN VLAN must be allowed on every trunk
- IP SLA: `frequency` in seconds, `timeout` and `threshold` in ms / remove the untracked copy of the route / the backup route has a higher distance and no `track`
- Check: `# show flow monitor <monitor-name> cache`, `# show monitor session <session-number>`, `# show ip sla statistics`, `# show track`, `# show archive log config all`

### ACLs, CoPP, and AAA
| Task                         | Commands |
| ---------------------------- | -------- |
| Line above a deny            | `(config)# ip access-list extended <acl-name-or-number>`<br>`(config-ext-nacl)# <sequence-number> permit <protocol> <source> <destination>` |
| CoPP class                   | `(config)# class-map <class-map-name>`<br>`(config-cmap)# match access-group name <acl-name>` |
| CoPP policy                  | `(config)# policy-map <policy-map-name>`<br>`(config-pmap)# class <class-map-name>`<br>`(config-pmap-c)# police <cir> conform-action transmit exceed-action drop`<br>`(config)# control-plane`<br>`(config-cp)# service-policy input <policy-map-name>` |
| Local login                  | `(config)# username <username> privilege 15 secret <password>`<br>`(config)# aaa new-model`<br>`(config)# aaa authentication login <list-name> local`<br>`(config-line)# login authentication <list-name>` |
| Start at `#` after login     | `(config)# aaa authorization exec <list-name> local`<br>`(config-line)# authorization exec <list-name>` |
| TACACS+ server and group     | `(config)# tacacs server <server-name>`<br>`(config-server-tacacs)# address ipv4 <ip-address>`<br>`(config-server-tacacs)# key <shared-secret>`<br>`(config)# aaa group server tacacs+ <group-name>`<br>`(config-sg-tacacs+)# server name <server-name>` |
| Server approves each command | `(config)# aaa authorization commands 15 <list-name> group <group-name> if-authenticated`<br>`(config)# aaa authorization config-commands`<br>`(config-line)# authorization commands 15 <list-name>` |
| Limit the VTY lines          | `(config-line)# transport input ssh`<br>`(config-line)# access-class <acl-name-or-number> in`<br>`(config-line)# exec-timeout <minutes> <seconds>` |
- The control plane takes one input policy: if it has one, add your class to that policy
- With a server, both lists end in `group <group-name> local` / RADIUS: same shape with `radius server`, and add `auth-port 1812 acct-port 1813` to the address (IOS default 1645 / 1646)
- Check: `# show policy-map control-plane`, `# test aaa group <group-name> <username> <password> legacy`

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

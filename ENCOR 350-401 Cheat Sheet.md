---
type: reference
domain: networking
status: draft
aliases:
  - ENCOR Cheat Sheet
---

# ENCOR 350-401 Cheat Sheet
Values to memorize for ENCOR v1.2 (live from 2026-03-19), using Cisco IOS defaults. Wireless, hardware/software switching mechanisms, and 802.1X/MAB/WebAuth were removed in v1.2 and are not included.

## Addresses
### IPv4 Multicast
| Address     | Used by                                                  |
| ----------- | -------------------------------------------------------- |
| 224.0.0.1   | All hosts / IGMP general query                           |
| 224.0.0.2   | All routers / HSRPv1                                     |
| 224.0.0.5   | OSPF all routers                                         |
| 224.0.0.6   | OSPF DR/BDR                                              |
| 224.0.0.10  | EIGRP                                                    |
| 224.0.0.13  | PIM                                                      |
| 224.0.0.18  | VRRP                                                     |
| 224.0.0.22  | IGMPv3 membership reports                                |
| 224.0.0.102 | HSRPv2                                                   |
| 224.0.1.39  | Auto-RP announce (candidate RP → mapping agent)          |
| 224.0.1.40  | Auto-RP discovery (mapping agent → all PIM routers)      |

| Range        | Purpose                                                         |
| ------------ | --------------------------------------------------------------- |
| 224.0.0.0/4  | All IPv4 multicast (former Class D)                             |
| 224.0.0.0/24 | Local network control / TTL 1, never forwarded by routers       |
| 224.0.1.0/24 | Internetwork control / routable control traffic such as Auto-RP |
| 232.0.0.0/8  | Source-Specific Multicast (SSM)                                 |
| 239.0.0.0/8  | Administratively scoped (private, organization-internal)        |

### IPv6
| Address           | Used by                                               |
| ----------------- | ----------------------------------------------------- |
| 2000::/3          | Global unicast                                        |
| FC00::/7          | Unique local                                          |
| FE80::/10         | Link-local / routing protocol next hops and neighbors |
| FF00::/8          | Multicast                                             |
| FF02::1           | All nodes                                             |
| FF02::2           | All routers                                           |
| FF02::5           | OSPFv3 all routers                                    |
| FF02::6           | OSPFv3 DR/BDR                                         |
| FF02::A           | EIGRP                                                 |
| FF02::D           | PIM                                                   |
| FF02::12          | VRRPv3                                                |
| FF02::66          | HSRPv2 (IPv6)                                         |
| FF02::1:FFxx:xxxx | Solicited-node / low 24 bits of the unicast address   |

### MAC
| MAC address    | Meaning                                                                       |
| -------------- | ----------------------------------------------------------------------------- |
| FFFF.FFFF.FFFF | Broadcast                                                                     |
| 0100.5Exx.xxxx | IPv4 multicast / low 23 bits of the group address, so 32 groups share one MAC |
| 3333.xxxx.xxxx | IPv6 multicast / low 32 bits of the group address                             |
| 0000.0C07.ACxx | HSRPv1 virtual MAC / `xx` = group number in hex                               |
| 0000.0C9F.Fxxx | HSRPv2 virtual MAC / `xxx` = group number in hex                              |
| 0000.5E00.01xx | VRRP virtual MAC / `xx` = group number in hex                                 |
| 0007.B400.xxyy | GLBP virtual MAC / `xx` = group, `yy` = AVF number                            |
| 0180.C200.0000 | IEEE STP/RSTP/MST BPDUs                                                       |
| 0100.0CCC.CCCD | Cisco PVST+/Rapid PVST+ BPDUs                                                 |
| 0100.0CCC.CCCC | Cisco CDP, VTP, DTP, PAgP                                                     |

## Timers
### Layer 2
| Protocol           | Timer           | Default                                                                  |
| ------------------ | --------------- | ------------------------------------------------------------------------ |
| STP (802.1D/PVST+) | Hello           | 2 s                                                                      |
| STP (802.1D/PVST+) | Max age         | 20 s                                                                     |
| STP (802.1D/PVST+) | Forward delay   | 15 s (listening and learning each)                                       |
| STP (802.1D/PVST+) | Convergence     | 30 s direct failure (2 × forward delay) / 50 s indirect (max age + 30 s) |
| RSTP / MST         | Neighbor loss   | 3 missed hellos = 6 s                                                    |
| LACP               | LACPDU interval | Slow 30 s (default) / fast 1 s; link removed after 3 missed              |

### Layer 3
| Protocol                       | Hello / keepalive | Dead / hold              | Notes                                                           |
| ------------------------------ | ----------------- | ------------------------ | --------------------------------------------------------------- |
| OSPF broadcast, point-to-point | 10 s              | 40 s                     | Must match neighbors / changing hello also changes dead         |
| EIGRP (most links)             | 5 s               | 15 s                     | Need not match / changing hello does not change hold            |
| EIGRP NBMA ≤ T1 (1.544 Mbps)   | 60 s              | 180 s                    |                                                                 |
| BGP                            | 60 s              | 180 s                    | Lower hold time of the two peers is used / keepalive = hold ÷ 3 |
| HSRP                           | 3 s               | 10 s                     | Millisecond timers only in HSRPv2                               |
| VRRP                           | 1 s               | 3 × advertisement + skew | Master down interval                                            |
| GLBP                           | 3 s               | 10 s                     |                                                                 |

| Protocol | Timer             | Default                      |
| -------- | ----------------- | ---------------------------- |
| OSPF     | LSA refresh       | 1800 s (30 min)              |
| OSPF     | LSA MaxAge        | 3600 s (60 min) / LSA purged |
| IGMP     | Query interval    | 60 s (Cisco IOS)             |
| IGMP     | Max response time | 10 s                         |
| IGMP     | Querier timeout   | 2 × query interval           |
| PIM      | Hello             | 30 s                         |
| PIM      | DR hold time      | 3.5 × hello = 105 s          |

## IDs, Priorities, and Ranges
### Layer 2
| Item                 | Value                                                                                        |
| -------------------- | -------------------------------------------------------------------------------------------- |
| VLAN ID              | 12 bits / 1–1005 normal (1002–1005 reserved), 1006–4094 extended / VLAN 1 default and native |
| 802.1Q tag           | 4 bytes: TPID 0x8100 (16 bits) + PCP/CoS (3) + DEI (1) + VLAN ID (12)                        |
| STP bridge ID        | Priority (4 bits) + extended system ID = VLAN (12 bits) + MAC (48 bits) / lowest wins        |
| STP bridge priority  | Default 32768 / multiples of 4096 / range 0–61440                                            |
| STP port ID          | Port priority (default 128, multiples of 16) + port number / lowest wins                     |
| MST                  | Instance 0 = IST                                                                             |
| LACP priorities      | System priority 32768, port priority 32768 / lower is preferred                              |
| EtherChannel members | LACP 16 (8 active + 8 standby) / PAgP 8                                                      |

| Link speed | STP short cost | STP long cost |
| ---------- | -------------- | ------------- |
| 10 Mbps    | 100            | 2,000,000     |
| 100 Mbps   | 19             | 200,000       |
| 1 Gbps     | 4              | 20,000        |
| 10 Gbps    | 2              | 2,000         |

### Administrative Distance
| Route source    | AD  |
| --------------- | --- |
| Connected       | 0   |
| Static          | 1   |
| eBGP            | 20  |
| EIGRP internal  | 90  |
| OSPF            | 110 |
| RIP             | 120 |
| EIGRP external  | 170 |
| iBGP            | 200 |
| Unreachable     | 255 |

### OSPF
- Priority: default 1, range 0–255, 0 = never DR/BDR / highest wins, then highest RID / no preemption
- Router ID: manual > highest loopback IP > highest active interface IP
- Cost: reference bandwidth 100 Mbps ÷ interface bandwidth / every link 100 Mbps or faster is cost 1 by default
- Area 0 is the backbone / every other area attaches to it

| LSA type | Name          | Originated by | Scope                                    |
| -------- | ------------- | ------------- | ---------------------------------------- |
| 1        | Router        | Every router  | Within the area                          |
| 2        | Network       | DR            | Within the area                          |
| 3        | Summary       | ABR           | Inter-area prefixes                      |
| 4        | ASBR summary  | ABR           | Location of an ASBR in another area      |
| 5        | External      | ASBR          | Whole OSPF domain except stub/NSSA areas |
| 7        | NSSA external | ASBR in NSSA  | NSSA only / ABR translates to type 5     |

| Area type      | Blocks        | Allows                 |
| -------------- | ------------- | ---------------------- |
| Stub           | Type 5        | Default route from ABR |
| Totally stubby | Types 3, 4, 5 | Default route from ABR |
| NSSA           | Type 5        | Type 7                 |
| Totally NSSA   | Types 3, 4, 5 | Type 7 + default route |

### EIGRP
- K values: K1 = K3 = 1, others 0 / bandwidth and delay only / must match neighbors
- Classic metric = 256 × (10^7 ÷ slowest bandwidth in kbps + total delay in tens of µs)
- Variance default 1 (equal-cost only) / `maximum-paths` default 4

### BGP
- ASN: 2-byte 1–65535, private 64512–65534 / 4-byte private 4200000000–4294967294
- Weight: default 0, 32768 for locally originated routes / Cisco-only, not advertised
- Local preference: default 100 / shared within the AS

| Order | Best path rule                          | Preferred              |
| ----- | --------------------------------------- | ---------------------- |
| 1     | Weight                                  | Highest                |
| 2     | Local preference                        | Highest                |
| 3     | Locally originated (network, aggregate) | Local over learned     |
| 4     | AS_PATH length                          | Shortest               |
| 5     | Origin                                  | IGP < EGP < incomplete |
| 6     | MED                                     | Lowest                 |
| 7     | eBGP over iBGP                          | eBGP                   |
| 8     | IGP metric to next hop                  | Lowest                 |
| 9     | Oldest eBGP path                        | Oldest                 |
| 10    | Router ID                               | Lowest                 |

### First Hop Redundancy
| Protocol | Priority                                  | Groups                 | Preemption |
| -------- | ----------------------------------------- | ---------------------- | ---------- |
| HSRPv1   | Default 100 / 0–255 / highest is active   | 0–255                  | Off        |
| HSRPv2   | Default 100 / 0–255 / highest is active   | 0–4095                 | Off        |
| VRRP     | Default 100 / 1–254 / 255 = address owner | 1–255                  | On         |
| GLBP     | Default 100 / highest is AVG              | Up to 4 AVFs per group | Off        |

### Other
| Item         | Value                                                                   |
| ------------ | ----------------------------------------------------------------------- |
| NTP stratum  | 1 = attached to reference clock / up to 15 usable / 16 = unsynchronized |
| VXLAN VNI    | 24 bits (~16 million segments) / 50 bytes of encapsulation overhead     |
| TrustSec SGT | 16 bits                                                                 |
| GRE overhead | 24 bytes minimum / tunnel IP MTU 1476 on a 1500-byte link               |

## QoS Markings
| Field         | Size   | Values                                                         |
| ------------- | ------ | -------------------------------------------------------------- |
| CoS (802.1p)  | 3 bits | 0–7 / voice = 5                                                |
| IP Precedence | 3 bits | 0–7 / upper 3 bits of the ToS byte                             |
| DSCP          | 6 bits | 0–63 / default (best effort) = 0                               |
| EF            | DSCP   | 46 / voice                                                     |
| AFxy          | DSCP   | 8x + 2y / class x = 1–4, drop y = 1–3 (higher y dropped first) |
| CSx           | DSCP   | 8x / backward compatible with IP Precedence x                  |

## Syslog Severity
| Level | Keyword       |
| ----- | ------------- |
| 0     | Emergencies   |
| 1     | Alerts        |
| 2     | Critical      |
| 3     | Errors        |
| 4     | Warnings      |
| 5     | Notifications |
| 6     | Informational |
| 7     | Debugging     |

- A configured level logs that level and every lower number
- Mnemonic: Every Awesome Cisco Engineer Will Need Ice cream Daily

## HTTP Response Codes
| Code | Meaning                                                         |
| ---- | --------------------------------------------------------------- |
| 200  | OK                                                              |
| 201  | Created (POST/PUT created a resource)                           |
| 202  | Accepted / Catalyst Center returns a task ID for async requests |
| 204  | No Content (success, empty body)                                |
| 400  | Bad Request (malformed syntax or payload)                       |
| 401  | Unauthorized (missing or invalid authentication)                |
| 403  | Forbidden (authenticated but not permitted)                     |
| 404  | Not Found                                                       |
| 500  | Internal Server Error                                           |

## Ports and Protocol Numbers
### TCP and UDP Ports
| Port        | Transport | Protocol                                                  |
| ----------- | --------- | --------------------------------------------------------- |
| 20 / 21     | TCP       | FTP data / control                                        |
| 22          | TCP       | SSH / Ansible (agentless)                                 |
| 23          | TCP       | Telnet                                                    |
| 49          | TCP       | TACACS+                                                   |
| 53          | UDP/TCP   | DNS                                                       |
| 67 / 68     | UDP       | DHCP server / client                                      |
| 69          | UDP       | TFTP                                                      |
| 80          | TCP       | HTTP                                                      |
| 123         | UDP       | NTP                                                       |
| 161 / 162   | UDP       | SNMP agent (get/set) / manager (traps, informs)           |
| 179         | TCP       | BGP                                                       |
| 443         | TCP       | HTTPS / RESTCONF, Catalyst Center and SD-WAN Manager APIs |
| 500         | UDP       | IKE                                                       |
| 514         | UDP       | Syslog                                                    |
| 639         | TCP       | MSDP                                                      |
| 830         | TCP       | NETCONF over SSH                                          |
| 1812 / 1813 | UDP       | RADIUS authentication / accounting (legacy 1645 / 1646)   |
| 1985        | UDP       | HSRP                                                      |
| 3222        | UDP       | GLBP                                                      |
| 4341 / 4342 | UDP       | LISP data / control                                       |
| 4500        | UDP       | IPsec NAT-T                                               |
| 4789        | UDP       | VXLAN                                                     |

### IP Protocol Numbers
| Number | Protocol                  |
| ------ | ------------------------- |
| 1      | ICMP                      |
| 2      | IGMP                      |
| 6      | TCP                       |
| 17     | UDP                       |
| 47     | GRE / also carries ERSPAN |
| 50     | ESP                       |
| 51     | AH                        |
| 88     | EIGRP                     |
| 89     | OSPF                      |
| 103    | PIM                       |
| 112    | VRRP                      |

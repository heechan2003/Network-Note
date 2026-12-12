---
type: concept
domain: cybersecurity
status: reviewed
aliases:
  - Firewall
commands:
  - "[[Networking/Cisco IOS/Commands/Zone-Based Policy Firewall (Cisco IOS)|Zone-Based Policy Firewall (Cisco IOS)]]"
---

# Firewalls
Firewalls enforce traffic policy at network, host, workload, or application boundaries
- One control in a layered design, not a complete perimeter
- Interconnect networks with different trust
- Can reduce exposed services, limit paths, log decisions, and mitigate some denial-of-service traffic
- Cannot by itself prevent every DoS attack, endpoint compromise, authorized misuse, application flaw, or traffic hidden inside allowed encrypted flows
![[Attachments/Cybersecurity/Firewalls/Exported image 20260724141330-0.png|firewall isolates organizations internal net from ...]]

## Stateless Packet Filter
Stateless filter decides independently for each packet using configured header fields and interface/direction context
- Source and destination IP addresses
- TCP/UDP source and destination ports
- ICMP message type
- TCP flag bits (SYN, ACK, FIN)

## Stateful Packet Filter
Tracks flow or connection state and permits packets consistent with that state
- Stateful handling for UDP and ICMP uses protocol-aware or timeout-based state not only TCP handshakes
- Track TCP SYN and TCP FIN
- Timeout inactive connections at firewalls

![[Attachments/Cybersecurity/Firewalls/Exported image 20260724141334-2.png|Stateful Packet Filtering ACL rule action source d...]]
- ACL augmented to check connection state table before admitting packet for the rule

## Security Zones
Logical / Physical segment of a network grouped together based on shared trust levels and access control policies

![[Firewalls-img-20260925-222250.png]]
Interfaces are assigned a relative trust level rather than being individually paired with every other interface
- Traffic from a higher-trust zone to a lower-trust zone is permitted by default
- Reverse direction requires an explicit policy

**Inside**
Trusted internal network, highest trust
- Internal LAN

**Outside**
Untrusted network such as the Internet, lowest trust
- External WAN

**DMZ**
intermediate trust, hosts services reachable from the outside
- Routing advertisements are not what defines a DMZ
- Firewall and routing policy limit paths among the Internet, DMZ, and internal networks

### Zone-Based Policy Firewall (ZBFW)
![[Firewalls-img-20260925-222744.png]]
Interfaces are grouped into zones, and policy is applied between zone pairs rather than per interface
- Cisco IOS commands: [[Networking/Cisco IOS/Commands/Zone-Based Policy Firewall (Cisco IOS)|Zone-Based Policy Firewall (Cisco IOS)]]
- An interface belongs to exactly one zone at a time
- Traffic between interfaces in same zone allowed by default
- Traffic between interfaces in different zones denied by default
- Traffic to/from the self zone is permitted by default unless a policy is applied to a zone pair involving self

## Application Gateways
An application proxy terminates one application connection and creates another,
allowing protocol-aware policy and content inspection
- Authentication is optional and application-specific

![[Attachments/Cybersecurity/Firewalls/Exported image 20260724141335-3.png|hosttogateway telnet session application gateway r...]]
1. Require all Telnet users to connect through the gateway.
2. For an authorized user, the gateway opens a separate Telnet connection to the destination and relays application data
3. Router filter blocks all telnet connections not originating from gateway

## Next-Generation Firewall (NGFW)
Stateful firewall that also inspects applications and threats
- Deep packet inspection: examines payload up to Layer 7 not only headers
- policy decides on application, user, and content, not only addresses and ports

### Required Capabilities

| Capability                   | What It Adds                                                                         |
| ---------------------------- | ------------------------------------------------------------------------------------ |
| Stateful inspection          | Standard firewall base: tracks connections and filters by address and port           |
| Integrated IPS               | Inspects permitted traffic for known attacks and blocks them inline                  |
| Application awareness        | Identifies applications regardless of port (Application Visibility and Control, AVC) |
| External threat intelligence | Updates IPS signatures and reputation data from feed such as Cisco Talos             |

### Additions
- URL filtering: Blocks websites by category or reputation
- Malware protection: Checks files crossing the firewall against reputation and sandbox results
- Identity-based policy: Rules written per user or group
	- learned from ISE or a directory
- TLS decryption: Decrypts and inspects encrypted traffic

### Cisco Secure Firewall

| Image                          | Function                                                                | Management                                                                                                     |
| ------------------------------ | ----------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------- |
| ASA                            | Legacy stateful firewall without IPS                                    | CLI, Adaptive Security Device Manager (ASDM), Cisco Security Manager (CSM), Cisco Defense Orchestrator (CDO)   |
| ASA with FirePOWER services    | ASA plus a separate Snort-based IPS image                               | Separate management application per image                                                                      |
| Firepower Threat Defense (FTD) | Single unified image merging ASA firewall functions and Snort-based IPS | Secure Firewall Management Center (FMC) centrally, or Secure Firewall Device Manager (FDM) on small appliances |
- FMC aggregates, correlates threat events and context from managed devices (single view of network security activity)

### Deployment Modes
| Mode       | Traffic Path                                                                                      | Blocks Traffic  |
| ---------- | ------------------------------------------------------------------------------------------------- | --------------- |
| Inline     | Through the firewall / forwarded after inspection                                                 | Yes             |
| Inline tap | Through the firewall / a copy is inspected                                                        | No, alerts only |
| Passive    | Copy only, from a [[Networking/Operations/Switch Port Analyzer (SPAN)\|SPAN]] port or network tap | No, alerts only |
- Inline tap tests policy on live traffic before switching to inline
- High availability: active/standby pair (standby takes over on failure)
- Clustering: all active multiple units act as one logical firewall
	- capacity grows with each added unit (scalability) and survives a unit failure

## Host Based
Software or operating-system control that filters traffic at an individual server or endpoint
- Tailor filtering rules to the host environment
- Independent of network topology
- Additional layer of protection

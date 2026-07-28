---
type: concept
domain: cybersecurity
status: imported
aliases:
  - Firewall
---

# Firewalls

Firewalls enforce traffic policy at network, host, workload, or application
boundaries. They are one control in a layered design, not a complete perimeter.

- Interconnect networks with different trust
- Can reduce exposed services, limit paths, log decisions, and mitigate some
  denial-of-service traffic
- Cannot by itself prevent every DoS attack, endpoint compromise, authorized
  misuse, application flaw, or traffic hidden inside allowed encrypted flows

![[Attachments/Cybersecurity/Firewalls/Exported image 20260724141330-0.png|firewall isolates organizations internal net from ...]]

## DMZ (Demilitarized Zone)

Hosts externally reachable services in a separately controlled network segment.
Routing advertisements are not what defines a DMZ; firewall and routing policy
limit paths among the Internet, DMZ, and internal networks.

![[Attachments/Cybersecurity/Firewalls/Exported image 20260724141332-1.png|Internet Private DMZ network Outside Inside router...]]

## Stateless Packet Filter

A stateless filter decides independently for each packet using configured
header fields and interface/direction context.

- Source and destination IP addresses
- TCP/UDP source and destination ports
- ICMP message type
- TCP flag bits (SYN, ACK, FIN)

## Stateful Packet Filter

Tracks flow or connection state and permits packets consistent with that state.
Stateful handling for UDP and ICMP uses protocol-aware or timeout-based state,
not only TCP handshakes.

- Track TCP SYN and TCP FIN
- Timeout inactive connections at firewalls

![[Attachments/Cybersecurity/Firewalls/Exported image 20260724141334-2.png|Stateful Packet Filtering ACL rule action source d...]]

- ACL augmented to check connection state table before admitting packet for the rule

## Application Gateways

An application proxy terminates one application connection and creates another,
allowing protocol-aware policy and content inspection. Authentication is
optional and application-specific; a gateway need not prompt for credentials.

![[Attachments/Cybersecurity/Firewalls/Exported image 20260724141335-3.png|hosttogateway telnet session application gateway r...]]

1. Require all Telnet users to connect through the gateway.
2. For an authorized user, the gateway opens a separate Telnet connection to
   the destination and relays application data.
3. Router filter blocks all telnet connections not originating from gateway.

## Host Based

Software or operating-system control that filters traffic at an individual
server or endpoint.

- Tailor filtering rules to the host environment
- Independent of network topology
- Additional layer of protection

## Related Notes

- [[Cybersecurity/Defensive Controls/Access Control Lists (ACLs)|Access Control Lists (ACLs)]]
- [[Cybersecurity/Detection and Analysis/Intrusion Detection Systems (IDS)|Intrusion Detection Systems (IDS)]]

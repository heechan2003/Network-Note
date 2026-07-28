---
type: concept
domain: cybersecurity
status: imported
aliases:
  - Firewall
---

# Firewalls

Perimeter Defense and a control point for monitoring and implementing access policies.

- Interconnect networks with different trust
- Prevents DoS, Illegal modification/access of internal data, allow only authorized users/hosts, Manage access for authorized users

![[Attachments/Cybersecurity/Firewalls/Exported image 20260724141330-0.png|firewall isolates organizations internal net from ...]]

## DMZ (De Militarized Zone)

Hosts organisation's externa facing services.

- Outside router only advertises servers in the DMZ

![[Attachments/Cybersecurity/Firewalls/Exported image 20260724141332-1.png|Internet Private DMZ network Outside Inside router...]]

## Stateless Packet Filter

Firewall filters packet-by-packet, decisions to forward/drop packet based on packet header values.

- Source IP, dest IP address
- TCP/UDP source, dest port num
- ICMP message type
- TCP flag bits (SYN, ACK, FIN)

## Stateful Packet Filter

Tracks status of every connection.

- Track TCP SYN and TCP FIN
- Timeout inactive connections at firewalls

![[Attachments/Cybersecurity/Firewalls/Exported image 20260724141334-2.png|Stateful Packet Filtering ACL rule action source d...]]

- ACL augmented to check connection state table before admitting packet for the rule

## Application Gateways

Application layer involved User-based access (Application specific filter).

- Requires user authentication, Prompts for username/password

![[Attachments/Cybersecurity/Firewalls/Exported image 20260724141335-3.png|hosttogateway telnet session application gateway r...]]

1. Require all telenet users to telnet through gateway.
2. For authorized users, gateway sets up telnet connection to dest host, gateway relays data between 2 connections.
3. Router filter blocks all telnet connections not originating from gateway.

## Host Based

Software module to secure an individual host (Servers, endpoint devices...).

- Tailor filtering rules to match host environmnet
- Independent of network topology
- Additional layer of protection

## Related Notes

- [[Cybersecurity/Defensive Controls/Access Control Lists (ACLs)|Access Control Lists (ACLs)]]
- [[Cybersecurity/Detection and Analysis/Intrusion Detection Systems (IDS)|Intrusion Detection Systems (IDS)]]

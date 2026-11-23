---
type: concept
domain: networking
status: reviewed
aliases:
  - DHCP
  - Dynamic Host Configuration Protocol
  - DHCPv6
sources:
  - https://www.rfc-editor.org/rfc/rfc2131
  - https://www.rfc-editor.org/rfc/rfc8415
commands:
  - "[[Networking/Cisco IOS/Commands/DHCP (Cisco IOS)|DHCP (Cisco IOS)]]"
---

# Dynamic Host Configuration Protocol (DHCP)
Client-server protocol for dynamically assigning IPv4 addresses and related parameters such as subnet mask, default gateway, and DNS servers

## DORA Process
Initial client broadcasts do not cross routers directly. A DHCP relay agent can forward them to a server on another subnet.

| DHCP Message | Delivery            | Purpose                                                        |
| ------------ | ------------------- | -------------------------------------------------------------- |
| Discover     | broadcast           | The client broadcasts message to find DHCP server              |
| Offer        | broadcast / unicast | The DHCP server offers an IP address to the client             |
| Request      | broadcast           | The client formally requests to use the offered address        |
| Acknowledge  | broadcast / unicast | The server sends an acknowledgement, confirming the IP address |
DHCP Release: A client can send a unicast DHCPRELEASE to relinquish a lease
On Windows, `ipconfig /release` requests this behavior; `ipconfig /renew`
instead attempts to renew a lease
 
## DHCP Relay
![[Attachments/Networking/Dynamic Host Configuration Protocol (DHCP)/Exported image 20260724103523-0.png|Src 192.168.1.1 Dst 192.168.10.10 Src 0.0.0.0 Dst ...]]
DHCP Relay agents (routers) forward DHCP messages to centralized DHCP server outside of local subnet
 
## DHCP Scopes
IP address range configured on DHCP server, each subnet has its own scope
- IP address
- Subnet mask
- Lease duration: The client normally attempts unicast renewal at T1 and  broadcast rebinding at T2, If the lease expires without renewal, it must stop  using the address
- DNS server
- Default gateways

## DHCPv6
IPv6 counterpart of DHCP (separate protocol rather than an extension)
- Clients send from their link-local address to `FF02::1:2` (all DHCP relay agents and servers) / UDP 546 to 547
- Clients are identified by a DUID (DHCP Unique Identifier) instead of a MAC address
- No default-gateway option: hosts always learn the gateway from RA

### Stateful DHCPv6
| DHCPv6 Message | Purpose                                     |
| -------------- | ------------------------------------------- |
| Solicit        | The client multicasts to locate servers     |
| Advertise      | A server offers addresses and options       |
| Request        | The client requests the offered addresses   |
| Reply          | The server confirms the assigned addresses  |
- Rapid Commit shortens the exchange to Solicit and Reply when both client and server support it

### Stateless DHCPv6
The host forms its address with SLAAC and uses DHCPv6 only for other parameters such as DNS servers
- RA M and O flags tell hosts to use DHCPv6 alongside SLAAC
- The client sends Information-Request and the server answers with Reply
- The server keeps no per-client address state

### DHCPv6 Relay
DHCPv6 has no broadcast
1. relay agent on the client link receives the multicast
2. wraps it in Relay-Forward and sends it to the server
3. server answers with Relay-Reply

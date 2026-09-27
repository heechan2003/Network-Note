---
type: concept
domain: networking
status: reviewed
aliases:
  - DHCP
  - Dynamic Host Configuration Protocol
sources:
  - https://www.rfc-editor.org/rfc/rfc2131
---

# Dynamic Host Configuration Protocol (DHCP)
Client-server protocol for dynamically assigning IPv4 addresses and related parameters such as subnet mask, default gateway, and DNS servers

Cisco IOS commands: [[Networking/Cisco IOS/Commands/DHCP (Cisco IOS)|DHCP (Cisco IOS)]]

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

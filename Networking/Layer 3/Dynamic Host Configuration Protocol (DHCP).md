---
type: concept
domain: networking
status: imported
aliases:
  - DHCP
  - Dynamic Host Configuration Protocol
---

# Dynamic Host Configuration Protocol (DHCP)

Client-server model for dynmaically assgining IP address, Subnet Mask, Default gateway, DNS server, etc
 
## DORA process

DHCP messages don't leave the local subnet

|   |   |   |
|---|---|---|
|Discover|broadcast|The client broadcasts message to find DHCP server|
|Offer|broadcast / unicast|The DHCP server offers an IP address to the client|
|Request|broadcast|The client formally requests to use the offered address|
|Acknowledge|broadcast / unicast|The server sends an acknowledgement, confirming the IP address|

DHCP Release: (ipconfig /renew) unicast DHCP release message to DHCP server
 
## DHCP Relay

![[Attachments/Networking/Dynamic Host Configuration Protocol (DHCP)/Exported image 20260724103523-0.png|Src 192.168.1.1 Dst 192.168.10.10 Src 0.0.0.0 Dst ...]]

DHCP Relay agents (routers) forward DHCP messages to centralized DHCP server outside of local subnet
 
## DHCP scopes

IP address range configured on DHCP server, each subnet has its own scope

- IP adress
- Subnet mask
- Lease duration: Client give up addresses at the end of the lease
- DNS server
- Default gateways

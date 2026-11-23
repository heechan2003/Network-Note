---
type: concept
domain: networking
status: reviewed
sources:
  - https://www.rfc-editor.org/rfc/rfc8200
  - https://www.rfc-editor.org/rfc/rfc4291
  - https://www.rfc-editor.org/rfc/rfc4861
  - https://www.rfc-editor.org/rfc/rfc6177
  - https://www.rfc-editor.org/rfc/rfc4862
  - https://www.rfc-editor.org/rfc/rfc8415
  - https://www.rfc-editor.org/rfc/rfc8106
commands:
  - "[[Networking/Cisco IOS/Commands/IPv6 (Cisco IOS)|IPv6 (Cisco IOS)]]"
---

# IPv6
IPv6 uses 128-bit addresses written in hexadecimal
- Native IPv6 or an operator-managed transition mechanism is preferred

## Header
The base header is fixed at 40 bytes (320 bits)
- Optional information is carried in extension headers
![[Attachments/Networking/IPv6/Exported image 20260724103431-0.png|Offsets Octet 0 1 2 3 Octet Bit 0 1 2 3 4 5 6 7 8 ...]]

| Header Field      | Size          | Description                                                                                    |
| ----------------- | ------------- | ---------------------------------------------------------------------------------------------- |
| Version           | 4 bits        | Fixed value of 6                                                                               |
| Traffic Class     | 8 bits        | Indicate high-priority traffic                                                                 |
| Flow Label        | 20 bits       | Identify speicifc traffic flows                                                                |
| Payload Length    | 16 bits       | Length, in bytes, after the base IPv6 header, including extension headers and upper-layer data |
| Next Header       | 8 bits        | Identifies the next extension header or upper-layer protocol                                   |
| Hop Limit         | 8 bits        | Decremented by 1 each router, Dropped when 0 (IPv4 TTL)                                        |
| Source, Dest Addr | 128 bits each | IPv6 source and destination                                                                    |
 
## Address
### Global Unicast Address
Public addresses used over the internet
- Globally unique
- `2000::/3` is the currently allocated general global-unicast space, while the addressing architecture treats other otherwise-unassigned unicast ranges as  global unicast unless a specification defines them differently
- End-site assignment size is an operational policy choice, commonly `/48` or `/56`; RFC 6177 deliberately does not mandate one size for every site
- `/64` is the normal subnet prefix length for IPv6 LANs and is required by  several address-configuration mechanisms

![[Attachments/Networking/IPv6/Exported image 20260724103433-1.png|20010DB88B00 0001 000000000000000164 48bit global ...]] 
### Unique Local Address
Private address that are not used over the internet
- Address block `fc00::/7`
- The locally assigned half, `fd00::/8`, is used with a pseudorandom 40-bit  global ID; the `fc00::/8` half has no generally deployed central assignment  mechanism
- Used freely within internal networks
![[Attachments/Networking/IPv6/Exported image 20260724103437-2.png|FD45 93AC 8A8F 0001000000000000000164 Indicates a ...]] 
### Link Local Address
Automatically generated on IPv6 interfaces
- address block FE80::/10
- Communicate within single link (subnet)
- Routing protocol peerings ([[Networking/Layer 3/Open Shortest Path First (OSPF)#OSPFv3|OSPFv3]] uses link-local addresses for neighbor adjacencies)
- NDP (Neighbor Discovery Protocol, IPv6 ARP replacement)
- Next hop address for static routes
![[Attachments/Networking/IPv6/Exported image 20260724103438-3.png|PC1 PC2 Dst 2001DB802 2 2 2 E 2001DB801 64 2001DB8...]] 
### Multicast Address
One-to-many addresses, IPv6 doesn't use broadcast  
address range FF00::/8 for multicast

**Scopes**
![[Attachments/Networking/IPv6/Exported image 20260724103442-5.png|Organizationlocal scope Global scope Sitelocal sco...]]

| Multicast Scope           | Reach                                               |
| ------------------------- | --------------------------------------------------- |
| FF01 (Interface-local)    | Packet doesn't leave the local device               |
| FF02 (Link-local)         | Packet remains in local subnet                      |
| FF05 (Site-local)         | May be forwarded within the configured site scope   |
| FF08 (Organization-local) | Wider in scope than site-local (Entire company/org) |
| FF0E (Global)             | No boundaries, routed over internet                 |

Well-known link-local group addresses are listed under [[Networking/Layer 3/Multicast#Multicast IP Address|Multicast IP Address]]

**Solicited-Node Multicast Address**  
Used in NDP (Neighbor Discovery Protocol) / Replacement to IPv4 ARP
![[Attachments/Networking/IPv6/Exported image 20260724103444-6.png|An IPV6 solicitednode multicast address is calcula...]] 
### Anycast Address
One-to-one-of-many: a route delivers traffic to one member, normally the topologically nearest according to routing policy.
- Multiple devices/servers are configured with same IPv6 address, Nearest device/server
- No specified range for anycast address, unicast address is specified as anycast 

### EUI-64 (Extended Unique Identifier) Address
Method of converting Mac address into 64-bit interface identifier
- Interface identifier \> host portion of /64 IPv6 address
![[Attachments/Networking/IPv6/Exported image 20260724103447-8.png|1 Divide the MAC address in half 1234 5678 90AB 12...]] 
### Unspecified Address
`::`
- Used when device doesn't yet know its IPv6 address
- IPv4 equivalent: 0.0.0.0
 
### Loopback Address
`::1`
- Test protocol stack on the local device
- IPv4 equivalent: conventionally `127.0.0.1` (within reserved `127.0.0.0/8`)
 
## Abbreviating
Leading 0s can be removed
![[Attachments/Networking/IPv6/Exported image 20260724103451-9.png|Leading Os can be removed 2001 0 88 000A 001B 20A1...]]  
Consecutive quartets of all 0s can be replaced with a double colon (::)
![[Attachments/Networking/IPv6/Exported image 20260724103453-10.png|20010DB80000000000000000008034BD 20010DB8 008034BD]]
- Can only be abbreviated once in IPv6 address
- Abbreviated :0000: \> :0: as well
 
## NDP (Neighbor Discovery Protocol)
Neighbor Discovery supports on-link address resolution, router and prefix discovery, neighbor reachability detection, redirects, and related functions
- Replaces ARP for IPv6 but is broader than ARP
 
### Neighbor Solicitation (NS): ICMPv6 Type 135
IPv4 ARP Request message equivalent
![[Attachments/Networking/IPv6/Exported image 20260724103454-11.png|2001db8 123456 2001db8 789abc R1 R2 G00 G00 Hi, wh...]] 
### Neighbor Advertisement (NA): ICMPv6 Type 136
IPv4 ARP Reply message equivalent
![[Attachments/Networking/IPv6/Exported image 20260724103456-12.png|2001db8 123456 2001db8 789abc R1 R2 G00 G00 Hi, my...]] 
### Router Solicitation (RS): ICMPv6 Type 133
Hosts multicast RS messages to prompt routers on the link to send Router Advertisements quickly
- Sent to Multicast address FF02::2 (all routers)
- Asks routers on local link to identify themselves
- Sent when interface is enabled/host is connected to network

### Router Advertisement (RA): ICMPv6 Type 134
Routers announce their presence and link parameters using RAs
- Sent to Multicast Address FF02::1 (all nodes)
- Router announces its presence and other information about the link
- Sent periodically as unsolicited multicast advertisements and in response to  RS; a solicited response may be multicast or unicast
![[Attachments/Networking/IPv6/Exported image 20260724103457-13.png|RS Any routers here? R1 2001db8 164 2001db8 264 R2...]] 
### SLAAC (Stateless Address Auto-configuration)
Hosts build their own global unicast address from the prefix in RA / no DHCPv6
- Requires a /64
- Default gateway is the RA's source address (the router's link-local)
- DNS servers can arrive in the RA itself (RDNSS option) when the host supports it

**Sequence**
1. RS → RA carrying the prefix
2. host appends an interface ID (EUI-64 or random)
3. DAD with NS/NA before the address is used

RA flags tell hosts whether to also use DHCPv6:

| M Flag | O Flag | Host Behavior                                             |
| ------ | ------ | --------------------------------------------------------- |
| 0      | 0      | SLAAC only                                                |
| 0      | 1      | SLAAC address, stateless DHCPv6 for DNS and other options |
| 1      | Any    | Addresses available from a stateful DHCPv6 server         |
### DAD (Duplicate Address Detection)
Allows hosts to check if other devices on the local link are using the same ipv6 address
- DAD is performed for tentative unicast addresses before they are assigned, unless specifically disabled or an applicable mechanism defines otherwise
- Uses NS and NA
- Send NS to own ipv6 / address unique if no NA
 
## IPv6 Static Routing
![[Attachments/Networking/IPv6/Exported image 20260724103458-14.png|ipv6 route destinationprefixlength nexthop exitint...]]
On Cisco IOS, a floating static route can be made less preferred by assigning a higher administrative distance. The default IPv6 route is `::/0`.

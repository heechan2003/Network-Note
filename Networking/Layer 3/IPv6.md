---
type: concept
domain: networking
status: imported
---

# IPv6

128-bit address, written in hexadecimal

- 6 to 4 tunnelling enabled to route to IPv4 infrastructure
 
## Header

## Header length is fixed (320 bits)

![[Attachments/Networking/IPv6/Exported image 20260724103431-0.png|Offsets Octet 0 1 2 3 Octet Bit 0 1 2 3 4 5 6 7 8 ...]]

|   |   |   |
|---|---|---|
|## Length|## 4 bits|## Fixed value of 6|
|Traffic Class|8 bits|Indicate high-priority traffic|
|Flow Label|20 bits|Identify speicifc traffic flows|
|Payload Length|16 bits|Length of encapsulated Layer 4 Segment in bytes|
|Next Header|8 bits|Type of next header of Layer 4 Segment (TCP or UDP)|
|Hop Limit|8 bits|Decremented by 1 each router, Dropped when 0 (IPv4 TTL)|
|Source, Dest Addr|128 bits each|IPv6 source and destination|
 
## RIR (Regional Internet Registries)

Distributed ip addresses to different regions

|   |   |
|---|---|
|Africa|AFRINIC|
|Asia-Pacific|APNIC|
|North America|ARIN|
|Latin America|LACNIC|
|Europe, Middle/Central Asia|RIPE NCC|
 
## Address

### Global Unicast Address

Public addresses used over the internet

- Globally unique
- /48 routing prefix, enterprise assigned
- /64 subnet preifx
- Originally defined as 2000::/3, now includes all addresses that aren't reserved

![[Attachments/Networking/IPv6/Exported image 20260724103433-1.png|20010DB88B00 0001 000000000000000164 48bit global ...]]  

### Unique Local Address

Private address that are not used over the internet

- address block FC00::/7 (FC00:: to FDFF:FFFF * 7) / updated to use from FD00
- Used freely within internal networks

![[Attachments/Networking/IPv6/Exported image 20260724103437-2.png|FD45 93AC 8A8F 0001000000000000000164 Indicates a ...]]  

### Link Local Address

Automatically generated on IPv6 interfaces

- address block FE80::/10
- Communicate within single link (subnet)
- Routing protocol peerings (OSPFv3 use for neighbor adjancies)
- NDP (Neighbor Discovery Protocol, IPv6 ARP replacement)
- Next hop address for static routes

![[Attachments/Networking/IPv6/Exported image 20260724103438-3.png|PC1 PC2 Dst 2001DB802 2 2 2 E 2001DB801 64 2001DB8...]]  

### Multicast Address

One-to-many addresses, IPv6 doesn't use broadcast  
address range FF00::/8 for multicast

![[Attachments/Networking/IPv6/Exported image 20260724103440-4.png|Purpose IPV6 Address IPv4 Address All nodeshosts f...]]  

**Scopes**

![[Attachments/Networking/IPv6/Exported image 20260724103442-5.png|Organizationlocal scope Global scope Sitelocal sco...]]

|   |   |
|---|---|
|FF01 (Interface-local)|Packet doesn't leave the local device|
|FF02 (Link-local)|Packet remains in local subnet|
|FF05 (Site-local)|Packet forwared by routers. Limited to a single physical location|
|FF08 (Organization-local)|Wider in scope than site-local (Entire company/org)|
|FF0E (Global)|No boundaries, routed over internet|
 
**Solicited-Node Multicast Address**  
Used in NDP (Neighbor Discovery Protocol) / Replacement to IPv4 ARP

![[Attachments/Networking/IPv6/Exported image 20260724103444-6.png|An IPV6 solicitednode multicast address is calcula...]]  

### Anycast Address

One-to-one-of-many (multiple possible destination, only sent to one nearest)

- Multiple devices/servers are configured with same IPv6 address, Nearest device/server
- No specified range for anycast address, unicast address is specified as anycast

![[Attachments/Networking/IPv6/Exported image 20260724103445-7.png|R1configint g00 R1 configifipv6 address 2001db811 ...]]  

### EUI-64 (Extended Unique Identifier) Address

Method of converting Mac address into 64-bit interface identifier

- Interface identifier \> host portion of /64 IPv6 address

![[Attachments/Networking/IPv6/Exported image 20260724103447-8.png|1 Divide the MAC address in half 1234 5678 90AB 12...]]  

### Unspecified Address

::/0

- Used when device doesn't yet know its IPv6 address
- IPv4 equivalent: 0.0.0.0
 
### Loopback Address

::1

- Test protocol stack on the local device
- IPv4 equivalent: 127.0.0.0/8 address range
 
## Abbreviating

Leading 0s can be removed
 ![[Attachments/Networking/IPv6/Exported image 20260724103451-9.png|Leading Os can be removed 2001 0 88 000A 001B 20A1...]]  

Consecutive quartets of all 0s can be replaced with a double colon (::)

![[Attachments/Networking/IPv6/Exported image 20260724103453-10.png|20010DB80000000000000000008034BD 20010DB8 008034BD]]

- Can only be abbreviated once in IPv6 address
- Abbreviated :0000: \> :0: as well
 
## NDP (Neighbor Discovery Protocol)

Replace IPv4 ARP  
Discover routers in the local network  
Configure MAC address from ipv6 address
 
### Neighbor Solicitation (NS): ICMPv6 Type 135

IPv4 ARP Request message equivalent

![[Attachments/Networking/IPv6/Exported image 20260724103454-11.png|2001db8 123456 2001db8 789abc R1 R2 G00 G00 Hi, wh...]]  

### Neighbor Advertisement (NA): ICMPv6 Type 136

IPv4 ARP Reply message equivalent

![[Attachments/Networking/IPv6/Exported image 20260724103456-12.png|2001db8 123456 2001db8 789abc R1 R2 G00 G00 Hi, my...]]  

### Router Solicitaion (RS): ICMPv6 Type 133

Host multicast to discover other routers for a network prefix

- Sent to Multicast address FF02::2 (all routers)
- Asks routers on local link to identify themselves
- Sent when interface is enabled/host is connected to network
 
### Router Advertisement (RA): ICMPv6 Type 134

Router multicast reply network prefix

- Sent to Multicast Address FF02::1 (all nodes)
- Router announces its precense, other information about the link
- Response to RS
- Send periodically

![[Attachments/Networking/IPv6/Exported image 20260724103457-13.png|RS Any routers here? R1 2001db8 164 2001db8 264 R2...]]  

### SLAAC (Stateless Address Auto-configuration)

RS/RA messages to learn IPv6 prefix of the local link, automatically generates an IPv6 address

- Interface ID generated with EUI-64 or randomly generated
 
### DAD (Duplicate Address Detection)

Allows hosts to check if other devices on the local link are using the same ipv6 address

- DAD performed when ipv6 is enabled on interface
- Uses NS and NA
- Send NS to own ipv6 / address unique if no NA
 
## IPv6 Static Routing

![[Attachments/Networking/IPv6/Exported image 20260724103458-14.png|ipv6 route destinationprefixlength nexthop exitint...]]

Floating static routes can be configured for defualt routes by raising ad

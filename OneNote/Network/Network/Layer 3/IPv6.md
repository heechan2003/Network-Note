# IPv6

128-bit address, written in hexadecimal

- 6 to 4 tunnelling enabled to route to IPv4 infrastructure
 
## Header

## Header length is fixed (320 bits)

![Offsets Octet 0 1 2 3 Octet Bit 0 1 2 3 4 5 6 7 8 ...](Exported%20image%2020260724103431-0.png)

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

![20010DB88B00 0001 000000000000000164 48bit global ...](Exported%20image%2020260724103433-1.png)  

### Unique Local Address

Private address that are not used over the internet

- address block FC00::/7 (FC00:: to FDFF:FFFF * 7) / updated to use from FD00
- Used freely within internal networks

![FD45 93AC 8A8F 0001000000000000000164 Indicates a ...](Exported%20image%2020260724103437-2.png)  

### Link Local Address

Automatically generated on IPv6 interfaces

- address block FE80::/10
- Communicate within single link (subnet)
- Routing protocol peerings (OSPFv3 use for neighbor adjancies)
- NDP (Neighbor Discovery Protocol, IPv6 ARP replacement)
- Next hop address for static routes

![PC1 PC2 Dst 2001DB802 2 2 2 E 2001DB801 64 2001DB8...](Exported%20image%2020260724103438-3.png)  

### Multicast Address

One-to-many addresses, IPv6 doesn't use broadcast  
address range FF00::/8 for multicast

![Purpose IPV6 Address IPv4 Address All nodeshosts f...](Exported%20image%2020260724103440-4.png)  

**Scopes**

![Organizationlocal scope Global scope Sitelocal sco...](Exported%20image%2020260724103442-5.png)

|   |   |
|---|---|
|FF01 (Interface-local)|Packet doesn't leave the local device|
|FF02 (Link-local)|Packet remains in local subnet|
|FF05 (Site-local)|Packet forwared by routers. Limited to a single physical location|
|FF08 (Organization-local)|Wider in scope than site-local (Entire company/org)|
|FF0E (Global)|No boundaries, routed over internet|
 
**Solicited-Node Multicast Address**  
Used in NDP (Neighbor Discovery Protocol) / Replacement to IPv4 ARP

![An IPV6 solicitednode multicast address is calcula...](Exported%20image%2020260724103444-6.png)  

### Anycast Address

One-to-one-of-many (multiple possible destination, only sent to one nearest)

- Multiple devices/servers are configured with same IPv6 address, Nearest device/server
- No specified range for anycast address, unicast address is specified as anycast

![R1configint g00 R1 configifipv6 address 2001db811 ...](Exported%20image%2020260724103445-7.png)  

### EUI-64 (Extended Unique Identifier) Address

Method of converting Mac address into 64-bit interface identifier

- Interface identifier \> host portion of /64 IPv6 address

![1 Divide the MAC address in half 1234 5678 90AB 12...](Exported%20image%2020260724103447-8.png)  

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
 ![Leading Os can be removed 2001 0 88 000A 001B 20A1...](Exported%20image%2020260724103451-9.png)  

Consecutive quartets of all 0s can be replaced with a double colon (::)

![20010DB80000000000000000008034BD 20010DB8 008034BD](Exported%20image%2020260724103453-10.png)

- Can only be abbreviated once in IPv6 address
- Abbreviated :0000: \> :0: as well
 
## NDP (Neighbor Discovery Protocol)

Replace IPv4 ARP  
Discover routers in the local network  
Configure MAC address from ipv6 address
 
### Neighbor Solicitation (NS): ICMPv6 Type 135

IPv4 ARP Request message equivalent

![2001db8 123456 2001db8 789abc R1 R2 G00 G00 Hi, wh...](Exported%20image%2020260724103454-11.png)  

### Neighbor Advertisement (NA): ICMPv6 Type 136

IPv4 ARP Reply message equivalent

![2001db8 123456 2001db8 789abc R1 R2 G00 G00 Hi, my...](Exported%20image%2020260724103456-12.png)  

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

![RS Any routers here? R1 2001db8 164 2001db8 264 R2...](Exported%20image%2020260724103457-13.png)  

### SLAAC (Stateless Address Auto-configuration)

RS/RA messages to learn IPv6 prefix of the local link, automatically generates an IPv6 address

- Interface ID generated with EUI-64 or randomly generated
 
### DAD (Duplicate Address Detection)

Allows hosts to check if other devices on the local link are using the same ipv6 address

- DAD performed when ipv6 is enabled on interface
- Uses NS and NA
- Send NS to own ipv6 / address unique if no NA
 
## IPv6 Static Routing

![ipv6 route destinationprefixlength nexthop exitint...](Exported%20image%2020260724103458-14.png)

Floating static routes can be configured for defualt routes by raising ad
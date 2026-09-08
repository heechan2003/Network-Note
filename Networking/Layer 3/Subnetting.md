---
type: concept
domain: networking
status: reviewed
aliases:
  - Subnet
  - IPv4 Subnetting
  - Number Systems and IPv4 Calculations
sources:
  - https://www.rfc-editor.org/rfc/rfc1918
  - https://www.rfc-editor.org/rfc/rfc4291
  - https://www.rfc-editor.org/rfc/rfc4632
  - https://www.rfc-editor.org/rfc/rfc6177
---

# Subnetting
Subnet is an IP prefix used for one logical network segment
- Hosts normally send directly to an on-link destination and use a router for an off-link destination
- Subnetting divides a larger address block into smaller prefixes

![[Attachments/Networking/Subnetting/Exported image 20260724103501-0.png|Screenshot 20250805 at 7.01.48 PM.png]]

## Number Systems
IPv4 subnetting uses binary to identify network and host bits
- Decimal is used to write IPv4 addresses and subnet masks
- Hexadecimal is used to write IPv6 addresses.

| Number system | Base | Common notation example |
|---|---:|---|
| Binary | 2 | `0b1101` |
| Decimal | 10 | `13` |
| Hexadecimal | 16 | `0x0D` |
![[Attachments/Networking/Subnetting/Exported image 20260724140724-0.png|Binary Hexadecimal 1 JEREMYS IT LAB Ob11011011 0x ...]]

### Bytes
A byte is eight bits.

| Name | Size |
|---|---:|
| 1 KiB | 2^10 = 1024 bytes |
| 1 MiB | 2^20 = 1048576 bytes |
| 1 GiB | 2^30 = 1073741824 bytes |

## Prefix Notation
CIDR notation writes an address followed by a slash and the number of network prefix bits
- A longer prefix identifies a smaller subnet
- IPv4 and IPv6 use the same prefix-length concept even though their addresses have different lengths

## IPv4 Subnetting
An IPv4 prefix length ranges from `/0` to `/32`. In `a.b.c.d/x`, the first `x` bits form the network prefix and the remaining bits identify addresses within
that prefix
- replaces historical fixed classful network and host boundaries

### Subnet Mask Example
Network address: `192.168.50.0`  
Subnet mask: `255.255.255.0`  
CIDR notation: `192.168.50.0/24`

The `/24` prefix means that the first 24 bits identify the network
For `223.1.1.2/27`, borrowing three bits beyond `/24` creates eight blocks of 32
addresses within the containing `/24`

### Magic Number Method
Octet prefix boundaries: `/0`, `/8`, `/16`, `/24`, `/32`  
Powers of two used for block sizes: 2, 4, 8, 16, 32, 64, 128, 256

For `172.16.88.200/23`, the `/23` prefix leaves one host bit in the third octet,
so the third-octet block size is 2. The address falls in the 88–89 block

- Network address: `172.16.88.0`
- Broadcast address: `172.16.89.255`
- Usable host addresses: `(2 × 256) - 2 = 510`
- Usable range: `172.16.88.1`–`172.16.89.254`

For `10.50.120.33` with subnet mask `255.255.255.240`, subtracting 240 from 256
gives a fourth-octet block size of 16. The mask is `/28`, and the address falls
in the 32–47 block

- Network address: `10.50.120.32`
- Broadcast address: `10.50.120.47`
- Usable host addresses: `16 - 2 = 14`

### Variable-Length Subnet Masks
Variable-length subnet masking creates subnets of different sizes from the same
address block
- Allocate requirements from largest to smallest to reduce fragmentation and make alignment errors easier to avoid

![[Attachments/Networking/Subnetting/Exported image 20260724103508-2.png|Tokyo LAN A Toronto LAN A 110 hosts Pointtopoint c...]]

### Wildcard Masks
A wildcard mask is commonly formed by taking the bitwise inverse of an IPv4
subnet mask, although some systems also allow non-contiguous wildcard masks

![[Attachments/Networking/Subnetting/Exported image 20260724140728-1.png|11111111.11111111.11111111.00000000 255 255 255 0 ...]]

- `0` means the corresponding address bit must match
- `1` means the corresponding address bit does not have to match

### Private and Loopback Prefixes
RFC 1918 reserves three IPv4 address blocks for private internets

![[Attachments/Networking/Subnetting/Exported image 20260724103506-1.png|IP address range Number of Classful Largest CIDR b...]]

The `127.0.0.0/8` block is reserved for IPv4 loopback
`127.0.0.1`: conventional host loopback address used to test local network stack

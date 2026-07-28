---
type: concept
domain: networking
status: reviewed
---

# Media Access Control (MAC)

Ensures multiple devices can share a link
 
## MAC Address (Layer 2, Data Link Layer)

Ethernet commonly uses 48-bit MAC addresses to identify interfaces on a local
link. An interface may have a manufacturer-assigned address, a locally
administered address, or a software-selected address.

- An EUI-48 address is 48 bits, normally written as 12 hexadecimal digits
- A universally administered address uses an IEEE-assigned organizational
  prefix and an extension value allocated by that organization; uniqueness
  depends on correct allocation
- A locally administered address can be assigned by software and need only be
  unique within its operational scope
- The U/L bit is the second least-significant bit of the first octet (`0` for
  universally administered, `1` for locally administered)
- Modified EUI-64 formation inverts the U/L bit when deriving an IPv6 interface
  identifier; this does not reverse the meaning of the bit in the MAC address
- Ingress Traffic: Movement of data or traffic into a network or system
    - Source-address learning creates dynamically learned MAC-table entries
- Egress traffic: Movement of data out of a network or toward an external
  destination
 
## Channel Partitioning

Pre-divide channels into slices/time frequency

- TDMA and FDMA divide access by time or frequency. Cellular systems use more
  advanced combinations of these ideas; modern switched wired Ethernet uses
  dedicated full-duplex links instead.

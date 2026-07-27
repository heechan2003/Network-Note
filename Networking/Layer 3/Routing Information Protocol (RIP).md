---
type: concept
domain: networking
status: imported
aliases:
  - RIP
  - Routing Information Protocol
---

# Routing Information Protocol (RIP)

Uses hop count as its metric, one router = one hop / maximum hop count is 15

- Distance Vector IGP

## ￼Messages

Request: To ask RIP-enabled neighbor routers to send their routing table  
Response: To send the local router's routing table to neighboring routers
 
## RIPv1

Advertises Classful addresses (Class A, B, C)

- doesn't support VLSM (Variable Length Subnet Mask), CIDR
- doesnt't include subnet mask information in advertisements
 
## RIPv2

- supports VLSM, CIDR
- Includes subnet masks
- messages are multicast to 224.0.0.9

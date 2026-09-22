---
type: concept
domain: networking
status: draft
aliases:
  - GRE
  - Generic Routing Encapsulation
---

# Generic Routing Encapsulation (GRE)
## GRE over IPsec
The original packet is encapsulated by GRE, then the resulting GRE packet is
protected by IPsec.
- GRE can carry multicast and multiple network-layer protocols, enabling routing adjacencies on platforms/designs that otherwise use a policy-based IPsec tunnel
- Route-based IPsec interfaces can make GRE unnecessary; select the overlay based on platform and requirements
 

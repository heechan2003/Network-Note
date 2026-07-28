---
type: concept
domain: foundations
status: imported
aliases:
  - Hardware Security Module
---

# Hardware Security Module (HSM)

A physical device that safeguards and manages cryptographic keys and performs cryptographic operations. HSMs may be network appliances, expansion cards, or other hardware modules, and commonly provide tamper-evident or tamper-resistant protections.

- Physical vault for cryptographic keys
 
## Secure Key Generation and Storage

Generates cryptographic keys and protects them against unauthorized use or extraction. The strength of those protections depends on the product, configuration, and applicable validation level.
 
## Cryptographic Processing

Performs sensitive operations such as TLS private-key operations, certificate or transaction signing, and key establishment on behalf of applications. This can keep key material inside the HSM and offload cryptographic work from application servers.

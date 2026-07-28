---
type: concept
domain: cybersecurity
status: imported
sources:
  - https://www.wireguard.com/protocol/
---

# WireGuard

WireGuard is an open-source Layer 3 VPN protocol and tunnel interface with a
small fixed cryptographic design. Performance and operational suitability must
be measured for the platform and deployment rather than assumed to be superior
to every IPsec or OpenVPN configuration.

- Encapsulates IP packets over UDP
- Uses a NoiseIK-based handshake with Curve25519, ChaCha20-Poly1305, BLAKE2s,
  and HKDF
- A responder avoids allocating session state or replying until the first
  handshake message authenticates for a configured peer
- Key distribution, identity lifecycle, address assignment, user
  authentication, and configuration delivery are deliberately outside the
  base protocol

![[Attachments/Cybersecurity/WireGuard/Exported image 20260724140924-0.jpeg|Various devices connected to a WireGuard VPN serve...]]

Creates a virtual network interface and associates permitted tunnel addresses
with peer public keys and UDP endpoints.
 ![[Attachments/Cybersecurity/WireGuard/Exported image 20260724140925-1.png|WireGuard Pros and Cons Pros Cons Relative newness...]]

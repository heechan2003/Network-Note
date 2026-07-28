---
type: concept
domain: cybersecurity
status: imported
aliases:
  - Key Exchange
---

# Diffie-Hellman Key Exchange

DH uses a private-public key pair to establish a shared secret, symmetric key

- Symmetric encryption, session temporal key derivation
 ![[Attachments/Cybersecurity/Diffie-Hellman Key Exchange/Exported image 20260724141020-0.png|DiffieHellman Key Exchange Alice Bob Alice and Bob...]]
![[Attachments/Cybersecurity/Diffie-Hellman Key Exchange/Exported image 20260724141023-1.png|DiffieHellman Key Exchange MiTM If Eve can Tamper ...]]

## ECC (Elliptic Curve Cryptography)

Encyrption purpose, for specific Elliptic Curve,

- point P or P, Q \> easy to determine 2P,3P...
- Impossible to decrypt P from Q and the starting point P

![[Attachments/Cybersecurity/Diffie-Hellman Key Exchange/Exported image 20260724141024-2.png|Adding Two Points Geometrically xP xQ We skip math...]] ![[Attachments/Cybersecurity/Diffie-Hellman Key Exchange/Exported image 20260724141026-3.png|Point Doubling xPxQ and yP yQ Since P Q, the line ...]]

## ECDH (Elliptic Curve DH)

1. **Public Setup**
2. Curve (E): Pick specific elliptic curve equation
3. Base Point (B): Picks starting point on the curve e.g. B = (2,4)
 
1. **Calculation**
2. Alice picks secret number a, e.g. 5. adds point B to itself 5 times (5 * B) using doubling/addition rule, results in new point. P = (7, 2)
3. Bob picks number b, e.g. 6 adds point 6 times to get point Q = (1, 6)
 
1. **Result**
2. They end up with the same number because of the way math works, final point becoming the shared password

![[Attachments/Cybersecurity/Diffie-Hellman Key Exchange/Exported image 20260724141028-4.png|aBB Ba.B]]

Eavesdrop on packet to see the curve, the base point B, final points P and Q, it is not easy to backtrack the secret number a and b

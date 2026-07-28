---
type: concept
domain: cybersecurity
status: reviewed
aliases:
  - Key Exchange
sources:
  - https://www.rfc-editor.org/rfc/rfc7748
  - https://www.rfc-editor.org/rfc/rfc5869
---

# Diffie-Hellman Key Exchange

Diffie-Hellman (DH) is a key-agreement family. Each peer combines its private
value with the other peer's public value to calculate the same shared secret
over an insecure channel.

- The raw shared secret should be processed by an appropriate key-derivation
  function and protocol transcript before use as symmetric keying material
- Basic DH does not authenticate either peer and is vulnerable to an active
  person-in-the-middle attack; authenticate the exchange with signatures,
  certificates, pre-shared keys, or an authenticated protocol
- Ephemeral DH (DHE/ECDHE) can provide forward secrecy when private ephemeral
  values are generated securely and erased
 ![[Attachments/Cybersecurity/Diffie-Hellman Key Exchange/Exported image 20260724141020-0.png|DiffieHellman Key Exchange Alice Bob Alice and Bob...]]
![[Attachments/Cybersecurity/Diffie-Hellman Key Exchange/Exported image 20260724141023-1.png|DiffieHellman Key Exchange MiTM If Eve can Tamper ...]]

## ECC (Elliptic Curve Cryptography)

Elliptic-curve cryptography uses groups formed from points on a specified
curve. Given a base point \(B\) and scalar \(a\), computing \(A=aB\) is
efficient; recovering \(a\) from suitable public parameters and \(A\) is the
elliptic-curve discrete-logarithm problem.

ECC is a mathematical family used by key-agreement and signature schemes; it
is not itself an encryption mode. Curves, point validation, encodings, random
number generation, and protocol choices must follow a vetted specification.

![[Attachments/Cybersecurity/Diffie-Hellman Key Exchange/Exported image 20260724141024-2.png|Adding Two Points Geometrically xP xQ We skip math...]] ![[Attachments/Cybersecurity/Diffie-Hellman Key Exchange/Exported image 20260724141026-3.png|Point Doubling xPxQ and yP yQ Since P Q, the line ...]]

## ECDH (Elliptic Curve DH)

1. Both peers use an agreed curve and base point \(B\).
2. Alice selects private scalar \(a\) and sends public point \(A=aB\).
3. Bob selects private scalar \(b\) and sends public point \(B_b=bB\).
4. Alice computes \(aB_b=abB\); Bob computes \(bA=abB\).
5. The encoded shared value feeds a specified KDF along with protocol context.

![[Attachments/Cybersecurity/Diffie-Hellman Key Exchange/Exported image 20260724141028-4.png|aBB Ba.B]]

A passive observer sees the public parameters and points but should not be able
to recover the private scalars for a secure, correctly implemented curve.
That property alone does not stop active substitution of public values.

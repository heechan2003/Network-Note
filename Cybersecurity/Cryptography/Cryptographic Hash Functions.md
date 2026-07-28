---
type: concept
domain: cybersecurity
status: imported
aliases:
  - Hash
sources:
  - https://csrc.nist.gov/pubs/fips/180-4/upd1/final
  - https://www.rfc-editor.org/rfc/rfc2104
---

# Cryptographic Hash Functions

A cryptographic hash function maps an arbitrary-length input to a fixed-length
digest. A digest is not a digital signature and provides no authenticity by
itself.

- Also called Hash Values, Hash Codes, Digests, Hashes

![[Attachments/Cybersecurity/Cryptographic Hash Functions/Exported image 20260724141031-0.png|large message m H Hash Function Hm]] ![[Attachments/Cybersecurity/Cryptographic Hash Functions/Exported image 20260724141036-1.png|MD2 128, 1989 MD4 128, 1990 MD5 128, 1991 SHA0, 19...]]

## Security Properties

### Collision Resistance

Computationally difficult to produce m and m' such that H(m) = H(m')  
Find two files with same hash

- Measured by the amount of work that would be needed to find a collision for hash function with high probability
- For an ideal \(L\)-bit hash, generic collision search takes about
  \(2^{L/2}\) work because of the birthday bound
 
### Preimage Resistance (Irreversibility)

Given random hash_value, computationally infeasible to find an x so that H(x) = hash_value  
Given the hash, find the file

- Measured by amount of work needed to have high probability of finding a preimage
- For an ideal \(L\)-bit hash, generic preimage search takes about \(2^L\)
  work; weaknesses in a specific function can reduce this
 
### Second Preimage Resistance

Computationally infeasible to find a second input that has the same hash value as any other specified input  
Given a file, find another file with the same hash

- Given input \(x\), it should be computationally infeasible to find a
  different \(x'\) such that \(H(x)=H(x')\)
- Security depends on the function, digest length, and message structure; the
  generic bound is not a guarantee for every construction
 
### Pseudorandom-Looking Output and Avalanche

A well-designed cryptographic hash has output that appears uniformly
distributed for ordinary analysis, and a small input change typically changes
about half the output bits. These are useful design/testing properties but do
not replace formal collision, preimage, or second-preimage analysis.
 
### SHA-1

SHA-1 produces a 160-bit digest, but practical collisions have been
demonstrated. Do not use SHA-1 where collision resistance is required, such as
new digital signatures or certificate issuance. Use a currently approved
SHA-2 or SHA-3 family algorithm as required by the protocol and policy.
 
## MAC (Message Authentication Code)

A MAC uses a shared secret key to authenticate a message and detect
modification.

- Successful verification shows that an entity with the shared key generated
  the tag; it does not distinguish which key holder
- A MAC does not provide public verifiability or non-repudiation
 ![[Attachments/Cybersecurity/Cryptographic Hash Functions/Exported image 20260724141037-2.png|63vb2a ... KEY KEY de71f2 ... de71f2 ...]]

### HMAC (Keyed-Hash based Message Authentication Code)

Standard hash-based MAC construction for message integrity and symmetric
origin authentication.

- Type of MAC that is based on hash functions along with a secret key
- Does not provide non-repudiation or public verifiability

![[Attachments/Cybersecurity/Cryptographic Hash Functions/Exported image 20260724141039-3.png|shared secret S HMAC Hm,s message H . m Hm,s m m a...]]

HMAC uses nested keyed hashes:

\[
\operatorname{HMAC}(K,m)=H((K'\oplus opad)\parallel
H((K'\oplus ipad)\parallel m))
\]

It is not the insecure ad-hoc construction `Hash(Key || Message)`. Use a
standard library, a suitable key, and a protocol-defined tag length.
 
Alice sends message \(m\) with \(\operatorname{HMAC}(s,m)\). Bob, who also
knows secret key \(s\), recomputes the tag and compares it in constant time.
 ![[Attachments/Cybersecurity/Cryptographic Hash Functions/Exported image 20260724141040-4.png|Secret key padded 1st Magic mask flips half of key...]]

## Hash Chain

Repeated hashing of a seed

1. Client generates a one-way chain from a random secret; a password needs an
   appropriate password-based derivation step and salt
2. Server stores an authenticated chain endpoint such as
   \(H^{1001}(secret)\)
3. Client sends \(H^{1000}(secret)\)
4. Server verifies
   \(H^{1001}(secret)=H(H^{1000}(secret))\), then stores the accepted
   \(H^{1000}(secret)\) as the next endpoint

After accepting a value, the server expects the preceding chain value next.
An attacker who races or compromises the verifier can still cause harm; use a
standard one-time-password or modern challenge-response protocol rather than
inventing a hash-chain login.
For content dissemination, a related construction can place the hash of the
next page in the current page so authenticated content is verified
sequentially.
 
### Code Dissemination

- Image fragmented into fix size segments - pages P
- hash value of last page Pn appended to previous page Pn-1, until first page
- Hash value of first page P1 signed with private key of base station (BS), verified by receivers using public key of BS, recursively authenticates each page

![[Attachments/Cybersecurity/Cryptographic Hash Functions/Exported image 20260724141042-5.png|h sign Sigh1 hash P P2 n2 Pn1 .. hash hash hash .....]]

## Merkle Hash Tree

Allows a set of values to be committed by one root hash. A membership proof
reveals the sibling hashes along the path from a leaf to the root. A signature
on the root can authenticate the commitment when its signing key is trusted.

- To reveal value \(v_i\), provide \(v_i\) and the sibling hashes needed to
  recompute the root

![[Attachments/Cybersecurity/Cryptographic Hash Functions/Exported image 20260724141044-6.png|MT Verify data integrity h18 118 Thash Red circles...]]

1. Verify Root's signature
2. Verify P1, assuming 8 leaves (prove P1 is part of original data set)
3. Compute Hash(P1)
4. Compute Hash(h1 || h2)
5. Compute Hash(h1-2 || h3-4)
6. Compute Hash(h1-4 || h5-8) Root_Calculated
    1. Compared with signed Root from BS, then P1 is authentic
 
### Code Dissemination

Non-sequential revelation: Unlike hash chain, verify packets in any order / vital for lossy wireless networks where packets arrive out of order or some are lost

- Firmware image split into pages
- Each page further split into packets, Merkle tree built for each page's packets
- Root of each page's tree is used in hash chain across pages
- First page's root is signed, ordered delivery and random loss tolerance with one signature

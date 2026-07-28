---
type: concept
domain: cybersecurity
status: reviewed
aliases:
  - Symmetric Key
sources:
  - https://csrc.nist.gov/pubs/fips/197/final
  - https://csrc.nist.gov/pubs/sp/800/131/a/r2/final
---

# Symmetric-Key Cryptography

![[Attachments/Cybersecurity/Symmetric-Key Cryptography/Exported image 20260724141048-0.png|K S K S 1 plaintext encryption ciphertext decrypti...]] ![[Attachments/Cybersecurity/Symmetric-Key Cryptography/Exported image 20260724141054-1.png|Shared Key Easy to forge messages MAC Message Auth...]]

Symmetric cryptography uses the same secret key, or efficiently related secret
keys, for protection and recovery. Encryption alone does not necessarily
provide integrity or authenticity; prefer a standardized authenticated-
encryption (AEAD) construction.
 
## Block Cipher

A block cipher is a keyed permutation over fixed-size blocks. A mode of
operation defines how to protect a message longer than one block.

- Some modes require padding; stream-like and AEAD modes may not
- Protocols such as TLS and IPsec define complete cipher suites and nonce/key
  rules, not a bare block cipher

$C = E_{k} \left(P\right)$

E function that takes k-bit Key and an n-bit plaintext block to produce n-bit Ciphertext block
 
**Security considerations**

- Exhaustive search of an ideal \(k\)-bit key space takes up to about \(2^k\)
  trials, but the algorithm and attack model can lower effective strength
- For an \(n\)-bit block size, collisions become likely after roughly
  \(2^{n/2}\) blocks under a key; the consequence depends on the mode
 
### CBC (Cipher Block Chaining)

CBC randomizes repeated plaintext blocks through chaining, provided each
message uses a suitable unpredictable IV. CBC encryption is malleable and does
not authenticate ciphertext; combine it with a correct encrypt-then-MAC design
or prefer a standardized AEAD mode.

![[Attachments/Cybersecurity/Symmetric-Key Cryptography/Exported image 20260724141055-2.png|t1 m1 HTTP1.1 block c1 k329aM02 cipher 17 m17 HTTP...]]
![[Attachments/Cybersecurity/Symmetric-Key Cryptography/Exported image 20260724141057-3.png|CBC Operations CBC Time 1 Time 2 Time n .. P1 P2 P...]]

**Mechanism**  
Encryption: $C_{i} = E_{k} \left(P_{i} \oplus C_{i - 1}\right)$

- Each block of plaintext is XORed with previous cipher text block before being encrypted

Decryption: $P_{i} = D_{k} \left(C_{i}\right) \oplus C_{i - 1}$
IV (Initialization Vector): IV used for the first block which doesn't have previous cipher text

- Must be unpredictable for ordinary CBC encryption and must not be reused in
  a way forbidden by the protocol
- Does not need to be secret
- Same as block size
 
Sender: Send one random value with very first message block, XOR with input block m(i), previous block of cipher text, c(i-1)

- c(0) is an IV transmitted to receiver in clear

![[Attachments/Cybersecurity/Symmetric-Key Cryptography/Exported image 20260724141058-4.png|First block c1 Ksm1 c0 mi ci1 block Subsequent blo...]]

Receiver: Decrypt with Ks, receiver knows c(i - 1), so the message

- A fresh IV is sent for each independently encrypted message or record

![[Attachments/Cybersecurity/Symmetric-Key Cryptography/Exported image 20260724141100-5.png|si Ksci mi ci1]]

### DES (Data Encryption Standard)

- Block Size 64 bits, Key Size 56 bits (Technically 64 but 8 is for parity, leaving 56 for entropy)
    - Key can be brute forced, block size is vulnerability
- CBC with DES uses a 64-bit IV because the IV matches the 64-bit block size
- Feistel Network
- 16 rounds
 
**Feistel Internal Logic**

1. 64 bit split into Left and Right (32 bits each)
2. New Left is simply old right
3. New right is the old left XORed with a round function of the old right:
   \(R_i=L_{i-1}\oplus F(R_{i-1},K_i)\)
 
**Round function \(F(R,K)\)**

- Expansion: 32 bit expanded to 48 bits
- Key Whitening: Expanded R XORed with 48 bit round key
- Substitution: 48 bits shrunk back to 32 bits / non-linear
- Permutation: 32 bits shuffled to provide diffusion
 
### 3DES

- Block size 64 bits. Three-key TDEA nominally uses 168 key bits, but its
  effective security strength is lower because of meet-in-the-middle attacks
- NIST disallows TDEA for applying new cryptographic protection; retain only
  narrowly permitted legacy processing where policy explicitly allows it

**Sweet32 Attack**  
For a 64-bit block cipher, birthday-bound collisions become likely around
\(2^{32}\) blocks under one key. In protocols such as TLS this can leak
information about repeated plaintext; it is not simply an IV-collision attack.
 
### AES (Advanced Encryption Standard)

- Block size 128 bits; key sizes 128, 192, or 256 bits
- 10 rounds, 12 rounds, 14 rounds per key sizes

![[Attachments/Cybersecurity/Symmetric-Key Cryptography/Exported image 20260724141102-6.png|AES Structure 128192256 bit key Repeat One block o...]]

**Mechanism**  
At the very last round, MixColumns stage is skipped

- SubBytes: Each byte is replaced by another using an S-box, Confusion
- ShiftRows: Rows of the 4 × 4 state are cyclically shifted, moving bytes
  across columns
- MixColumns: Each column is transformed with finite-field matrix
  multiplication to provide diffusion
- AddRoundKey: The state is XORed with the subkey for that round: Key Whitening
 
**Modes**

- ECB (Electronic Codebook mode): Encrypts each block independently and leaks
  repeated-block patterns; unsuitable for general message encryption
- CBC (Cipher Block Chaining mode): XORs each plaintext block with the previous
  ciphertext block before encryption
- CTR (Counter Mode): Using AES to behave like a stream cipher, Feed Counter (instead of plaintext) to block, produces random output, XOR with plaintext

CTR requires a unique counter/nonce for every message under a key and provides
no integrity by itself. Modern protocols commonly use AEAD modes such as
AES-GCM or ChaCha20-Poly1305.
 
## Stream Cipher

A stream cipher generates a pseudorandom keystream that is combined with the
plaintext. Implementations commonly process many bytes at once; speed and
resource use depend on the algorithm and hardware.
 
### XOR + PRNG Logic

![[Attachments/Cybersecurity/Symmetric-Key Cryptography/Exported image 20260724141103-7.png|Ci Pi O Si Pi Ci O Si]]

Keystream (S): pseudorandom sequence generated from a secret key and
nonce/initialization value.

- A key/nonce pair must never repeat. Keystream reuse reveals the XOR of the
  plaintexts and can enable forgeries in combined modes

![[Attachments/Cybersecurity/Symmetric-Key Cryptography/Exported image 20260724141108-8.png|1. C1 P1 S 2. C2 P2 0 S 3. An attacker can XOR the...]]

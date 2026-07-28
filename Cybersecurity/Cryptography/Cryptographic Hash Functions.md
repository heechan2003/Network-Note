---
type: concept
domain: cybersecurity
status: imported
aliases:
  - Hash
---

# Cryptographic Hash Functions

Function H() takes as input an aribtary length message and outputs a fixed-length string; message signature

- Also called Hash Values, Hash Codes, Digests, Hashes

![[Attachments/Cybersecurity/Cryptographic Hash Functions/Exported image 20260724141031-0.png|large message m H Hash Function Hm]] ![[Attachments/Cybersecurity/Cryptographic Hash Functions/Exported image 20260724141036-1.png|MD2 128, 1989 MD4 128, 1990 MD5 128, 1991 SHA0, 19...]]

## Security Properties

### Collision Resistance

Computationally difficult to produce m and m' such that H(m) = H(m')  
Find two files with same hash

- Measured by the amount of work that would be needed to find a collision for hash function with high probability
- i.e. L-bit hash function, expected security strength for collision resistance is L/2 bits
 
### Preimage Resistance (Irreversibility)

Given random hash_value, computationally infeasible to find an x so that H(x) = hash_value  
Given the hash, find the file

- Measured by amount of work needed to have high probability of finding a preimage
- expected strength of hash function is length of hash value produced by function
 
### Second Preimage Resistance

Computationally infeasible to find a second input that has the same hash value as any other specified input  
Given a file, find another file with the same hash

- Given input x, not possible to find x' such that H(x) = H(x')
- Measured by the amound of work that would be needed to have high probability finding a second preimage for a hash function
 
### MD Randomness

Message digest of hashing should have a random pattern

- Any bit in digest is "1" half the time
- Change input one bit, hash change half of the digest bits
- Diffusion: Poor randomization then cryptanalyst can make predictions about the input with only the output
 
### SHA-1

Digest Generation: Algorithm takes input of any length and compresses it into a fixed-size 160-bit fingerprint
 
## MAC (Message Authentication Code)

Authentication code using a secret (shared / symmetric) key when calculating digest

- Message came from someone that knows the key
- Provides Integrity and Authentication, Can't provide non-repudiation ()
 ![[Attachments/Cybersecurity/Cryptographic Hash Functions/Exported image 20260724141037-2.png|63vb2a ... KEY KEY de71f2 ... de71f2 ...]]

### HMAC (Keyed-Hash based Message Authentication Code)

Critical tool for achieving both message integrity and authentication

- HMAC = Hash(Key + Message) , MAC(Mx, sequence || data)
- Type of MAC that is based on hash functions along with a secret key
- Can't provide non-repudiation, No public verifiability
- Ideal for client-server architecture

![[Attachments/Cybersecurity/Cryptographic Hash Functions/Exported image 20260724141039-3.png|shared secret S HMAC Hm,s message H . m Hm,s m m a...]]

HMAC takes both the message and secret key as inputs, process invloves running the data an the authentication key through a hash function twice
 
Alice sends message m along with H(m, s)  
Alice and Bob only know the secret key s  
Bob independently calculates the hash using shared secret and compares it to the received value
 ![[Attachments/Cybersecurity/Cryptographic Hash Functions/Exported image 20260724141040-4.png|Secret key padded 1st Magic mask flips half of key...]]

## Hash Chain

Repeated hashing of a seed

1. Client generate K (k = 1000) hashes for the password
2. Server generates k+1 hashes (Only stores H^1001(password)
3. Client sedns H^1000(password)
4. Server computes and matches H^1001(password) = H(H^1000(password))
    1. Match found, stores H^1000(password)

Eavedroppers can't use H^1000(password) even captured as server expects H^999(password)  
Links page sequentially, verifies page 1 to trust page 2 and so on
 
### Code Dissemination

- Image fragmented into fix size segments - pages P
- hash value of last page Pn appended to previous page Pn-1, until first page
- Hash value of first page P1 signed with private key of base station (BS), verified by receivers using public key of BS, recursively authenticates each page

![[Attachments/Cybersecurity/Cryptographic Hash Functions/Exported image 20260724141042-5.png|h sign Sigh1 hash P P2 n2 Pn1 .. hash hash hash .....]]

## Merkle Hash Tree

Allow pre-authentication of a set of value with a single digital signature (root of the tree) and for relevation of those values

- Revealing value vi, reveal all value assigned to te sibling vertices on the path from vi' to the root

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

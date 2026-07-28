---
type: concept
domain: cybersecurity
status: imported
aliases:
  - Symmetric Key
---

# Symmetric-Key Cryptography

![[Attachments/Cybersecurity/Symmetric-Key Cryptography/Exported image 20260724141048-0.png|K S K S 1 plaintext encryption ciphertext decrypti...]] ![[Attachments/Cybersecurity/Symmetric-Key Cryptography/Exported image 20260724141054-1.png|Shared Key Easy to forge messages MAC Message Auth...]]

Shares same (symmetric) key
 
## Block Cipher

Break plaintext into equal-size blocks, Encrypt each block as a unit

- SSL, IPSEC
- Full block ciphers are not scalable
- Often require padding to align input with key mapping

$C = E_{k} \left(P\right)$

E function that takes k-bit Key and an n-bit plaintext block to produce n-bit Ciphertext block
 
**Security bits of Symmetric Key Block Cipher**

- Key Size k: 2^k
- Block size n: 2^(n/2)
 
### CBC (Cipher Block Chaining)

Cipher Block: Same cipher text produced for repeated input block

![[Attachments/Cybersecurity/Symmetric-Key Cryptography/Exported image 20260724141055-2.png|t1 m1 HTTP1.1 block c1 k329aM02 cipher 17 m17 HTTP...]]
![[Attachments/Cybersecurity/Symmetric-Key Cryptography/Exported image 20260724141057-3.png|CBC Operations CBC Time 1 Time 2 Time n .. P1 P2 P...]]

**Mechanism**  
Encryption: $C_{i} = E_{k} \left(F_{i} \oplus C_{i - 1}\right)$

- Each block of plaintext is XORed with previous cipher text block before being encrypted

Decryption: $F_{i} = D_{k} \left(C_{i}\right) \oplus C_{i - 1}$  
IV (Initialization Vector): IV used for the first block which doesn't have previous cipher text

- Must be random
- Does not need to be secret
- Same as block size
 
Sender: Send one random value with very first message block, XOR with input block m(i), previous block of cipher text, c(i-1)

- c(0) is an IV transmitted to receiver in clear

![[Attachments/Cybersecurity/Symmetric-Key Cryptography/Exported image 20260724141058-4.png|First block c1 Ksm1 c0 mi ci1 block Subsequent blo...]]

Receiver: Decrypt with Ks, receiver knows c(i - 1), so the message

- IV sent only once

![[Attachments/Cybersecurity/Symmetric-Key Cryptography/Exported image 20260724141100-5.png|si Ksci mi ci1]]

### DES (Data Encryption Standard)

- Block Size 64 bits, Key Size 56 bits (Technically 64 but 8 is for parity, leaving 56 for entropy)
    - Key can be brute forced, block size is vulnerability
- 24 bits IV size
- Feistel Network
- 16 rounds
 
**Feistal Internal Logic**

1. 64 bit split into Left and Right (32 bits each)
2. New Left is simply old right
3. New Right is the old Left XORed with a Round function of the Old Right $R_{i} = L_{i - 1} \oplus F \left(R_{i - 1 &nbsp;} , &nbsp; K_{i}\right)$
 
**F Function** $F \left(R , &nbsp; K\right)$

- Expansion: 32 bit expanded to 48 bits
- Key Whitening: Expanded R XORed with 48 bit round key
- Substitution: 48 bits shrunk back to 32 bits / non-linear
- Permutation: 32 bits shuffled to provide diffusion
 
### 3DES

- Block Size 64 bits, Key size 168 bits (3 different keys encrypt(decrypt(encrypt(m))
    - Block Size was the vulnerability, key can't be brute forced

**Sweet32 Attack**  
Same Ciphertext produced using CBC mode can be used to decrypt plaintext

- IV Collision happens after encrypting 2^32 blocks with same key (64/2 bits)
 
### AES (Advanced Encryption Standard)

- Block Size 128 bits, Key Sizes 128, 196, 256 bits
- 10 rounds, 12 rounds, 14 rounds per key sizes

![[Attachments/Cybersecurity/Symmetric-Key Cryptography/Exported image 20260724141102-6.png|AES Structure 128192256 bit key Repeat One block o...]]

**Mechanism**  
At the very last round, MixColumns stage is skipped

- SubBytes: Each byte is replaced by another using an S-box, Confusion
- ShittRows: Rows of the 4 x 4 matrix are shifted to the left, Diffusion (Intra-column)
- MixColumns: Mathematically mixed using matrix multiplication, Diffusion (Intra-column)
- AddRoundKey: The state is XORed with the subkey for that round: Key Whitening
 
**Modes**

- ECB (Electronic Code book mode): Split plaintext into blocks, encrypt each block using block cipher (Done in Parallel)
- CBC (Cipher Block Chaining mode): Split plaintext into blocks, XOR each block with result of encrypting previous block
- CTR (Counter Mode): Using AES to behave like a stream cipher, Feed Counter (instead of plaintext) to block, produces random output, XOR with plaintext
 
## Stream Cipher

Faster, leaner siblings of block ciphers. Encrypts one bit (or byte) at a time instead of waiting for chunks of data
 
### XOR + PRNG Logic

![[Attachments/Cybersecurity/Symmetric-Key Cryptography/Exported image 20260724141103-7.png|Ci Pi O Si Pi Ci O Si]]

Keystream (S): pseudo-random sequence of bits generated from a secret key and an IV (Initalization vector)

- Keystream should never be reused

![[Attachments/Cybersecurity/Symmetric-Key Cryptography/Exported image 20260724141108-8.png|1. C1 P1 S 2. C2 P2 0 S 3. An attacker can XOR the...]]

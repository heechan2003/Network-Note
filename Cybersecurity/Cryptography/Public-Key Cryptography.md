---
type: concept
domain: cybersecurity
status: imported
aliases:
  - Asymmetric Key
  - Asymmetric-Key Cryptography
---

# Public-Key Cryptography

Public Key Cryptography

- Sender, Receiver does not share secret key
- Public encryption key known to all, Private Decyrption key known only to receiver

![[Attachments/Cybersecurity/Public-Key Cryptography/Exported image 20260724141112-0.png|K Bobs public B key PK Bobs private B key plaintex...]]

## RSA (Asymmetric Encryption)

Public-key Encyrption Algorithm

- Public Key: (n, e)
- Private Key: (n, d)
 
### Setup

1. Pick two large prime numbers p and q (e.g. 1024 bits each)
2. Compute n = p * q (n part of both keys)
3. Compute z = (p - 1)(q - 1)
4. Pick e that has no common factors with z (public exponent)
5. Computes d such that e * d mod z = 1, d is modular inverse of e (private exponent)
6. Public key = (n, e), Private Key = (n, d)
 
m = message

- Encryption: c = m^e mod n
- Decryption: m = c^d mod n
 
### Small RSA signature

Short-lived small RSA keys (384 bits)  
Preiodically send out new public key signed with strong signature

- 48-byte signature per packet
- Relatively low computation overhead, no buffering, no verification delay, scalable
- Relatively high communication overhead, Need time synchronization, Not robust to packet loss
 
## Group Key Management

### TBK (Trivial Broadcast Encryption)

Encrypt group key with each recipient's public key -\> O(t) ciphertext size, only suitable for small t \<\< n

- Linear cipher text O(t) for key distribution

![[Attachments/Cybersecurity/Public-Key Cryptography/Exported image 20260724141113-1.png|Server side Node side Broadcast Ot ciphertext PK1 ...]]

### Shamir Secret Sharing

Split secret into shares, a threshold number of shares required to reconstruct secret
 
## Public Key Certificate

Electronic document used to prove validity of public key

- aka Digital Certificate or Identity Certificate
- In X.509 formats (format standard for PKI certs)
- CRL(Certification Revocation List): List of all revoked certs
 
**Key Ingredients**

- information about key
- Identity of its owner
- Digital signature of entity that verified the certificate's content
 
### Lifecycle

- **Enrollment:** Request cert
- **Issuance:** Validate identity of entity, issue cert
- **Validation:** Confirm cert is valid and hasn't expired or been revoked
- **Revocation:** Expiration date specified when first issued, date reached and cert invalid
- **Renewal:** Renew cert upon expiration
 
### Certification Store

Store list of certs that user trusts, managed by users themselves

- Disables an insecure cert before reported
- Certificate Pinning: Associating certs, public key with a host
 
## Public Key Infrastructure

Set of roles, policies, hardware, software and procedures needed to create, manage, distribute, use, store and revoke digital certificates and manage key-encryption

![[Attachments/Cybersecurity/Public-Key Cryptography/Exported image 20260724141115-2.png|Alice Bob KO O Registration Certification Validati...]]

**Key Points of PKI Security**

- Humans follow security rules
- RA/VA/CAs are responsible
- Encryption algorithms are secure

![[Attachments/Cybersecurity/Public-Key Cryptography/Exported image 20260724141117-3.png|KCA K X CAs private key Invalid certificate Certif...]]

### RA (Registration Authority)

Verify the identity of entity

![[Attachments/Cybersecurity/Public-Key Cryptography/Exported image 20260724141119-4.png|Photo Card John GITREN CENTENNIAL PLAZA Jale Citig...]]

- Alice request for certificate, provided proof of identity to RA
- RA verifies identity and gives approval to CA
 
### CA (Certification Authority)

Binds public key to particular entity

- Hierarchical Structure: Root CA (level 1) \> Subordinate CA (level 2)

![[Attachments/Cybersecurity/Public-Key Cryptography/Exported image 20260724141121-5.png|KA Digital Alices public key signature encrypt K A...]]

- Provides public key with proofed identity
- CA creates certificate binding Alice to its public key
 
**CA Authority Hierarchy**  
Root CA (Level 1), Subordinate CAs (Level 2+)

![[Attachments/Cybersecurity/Public-Key Cryptography/Exported image 20260724141126-6.png|Chain of trust Start from Root CA Top down Upperle...]]

### VA (Validation Authority)

Verify the digtial certificates

![[Attachments/Cybersecurity/Public-Key Cryptography/Exported image 20260724141127-7.png|KO Certificate from Alice Verification Bob X . Val...]]

- Bob sends certs to VA
- VA verifies signature of certs and sends results back to Bob
 
## Digital Signature

Cryptographic technique analogous to hand-written signatures

- Authentication: Private key encrypted, Public key decrypted
- Integrity: Private key encrypted message, if message modified can't decrypt
- Non-repudiation: Private key, Public key pair confirms the user
- No confidentiality as decrypted with public key
 ![[Attachments/Cybersecurity/Public-Key Cryptography/Exported image 20260724141129-8.png|Bobs message, m Bobs private B key m,KBm Dear Alic...]]

Bob Signs m by encrypting with his private key, creating signed message, PrivateKeyBob(m)  
Alice receives m with signature: m, PrivateKeyBob(m)  
Alice verifies with PublicKeyBob(PrivateKeyBob(m)) = m
 ![[Attachments/Cybersecurity/Public-Key Cryptography/Exported image 20260724141130-9.png|Bob sends digitally signed message Alice verifies ...]]

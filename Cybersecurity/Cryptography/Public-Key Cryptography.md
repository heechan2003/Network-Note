---
type: concept
domain: cybersecurity
status: imported
aliases:
  - Asymmetric Key
  - Asymmetric-Key Cryptography
sources:
  - https://www.rfc-editor.org/rfc/rfc8017
  - https://csrc.nist.gov/pubs/fips/186-5/final
---

# Public-Key Cryptography

Public-key cryptography uses a mathematically related public/private key pair.
Depending on the algorithm and scheme, a public key verifies signatures or
protects keying material, while the private key signs or recovers it.

- Not every public-key algorithm supports both encryption and signatures
- Public keys need authentic binding to an identity or endpoint
- Private-key confidentiality and use controls are critical

![[Attachments/Cybersecurity/Public-Key Cryptography/Exported image 20260724141112-0.png|K Bobs public B key PK Bobs private B key plaintex...]]

## RSA (Asymmetric Encryption)

RSA is a public-key primitive used by standardized encryption and signature
schemes.

- Public Key: (n, e)
- Private Key: (n, d)
 
### Setup

1. Generate two large secret primes \(p\) and \(q\) using an approved
   implementation
2. Compute n = p * q (n part of both keys)
3. Compute z = (p - 1)(q - 1)
4. Pick e that has no common factors with z (public exponent)
5. Computes d such that e * d mod z = 1, d is modular inverse of e (private exponent)
6. Public key = (n, e), Private Key = (n, d)
 
The equations \(c=m^e \bmod n\) and \(m=c^d \bmod n\) describe the textbook
primitive for an encoded integer. Textbook RSA is deterministic and insecure.
Use a maintained cryptographic library and a standardized scheme: RSAES-OAEP
for encryption where RSA encryption is still required, and RSASSA-PSS for new
RSA signatures. Key-size requirements depend on security strength and policy;
1024-bit RSA and smaller are obsolete.
 
### Small RSA signature

RSA moduli of 384 bits are trivially factorable by modern standards and must
not be used, even for short-lived keys. A construction that signs a small
ephemeral public key does not make that weak key safe. Use a reviewed
packet-authentication protocol rather than designing a per-packet signature
scheme from this historical example.
 
## Group Key Management

### TBK (Trivial Broadcast Encryption)

Encrypt the group key separately for each of \(t\) recipients, producing
\(O(t)\) ciphertext overhead and scaling only to relatively small groups.

- Linear cipher text O(t) for key distribution

![[Attachments/Cybersecurity/Public-Key Cryptography/Exported image 20260724141113-1.png|Server side Node side Broadcast Ot ciphertext PK1 ...]]

### Shamir Secret Sharing

Split secret into shares, a threshold number of shares required to reconstruct secret
 
## Public Key Certificate

Electronic document used to prove validity of public key

- aka Digital Certificate or Identity Certificate
- X.509 is the dominant certificate format for Internet PKI
- A certificate revocation list (CRL) identifies certificates revoked by a
  particular issuer and scope; it is not a global list of every revoked
  certificate
 
**Key Ingredients**

- information about key
- Identity of its owner
- Digital signature of entity that verified the certificate's content
 
### Lifecycle

- **Enrollment:** Request cert
- **Issuance:** Validate identity of entity, issue cert
- **Validation:** Build and validate a path to a trust anchor and check names,
  time validity, constraints, key usage, algorithms, and revocation policy
- **Revocation:** Invalidate a certificate before its scheduled expiry when
  policy and relying-party mechanisms support it
- **Expiration:** Stop accepting the certificate after its `notAfter` time
- **Renewal/reissuance:** Obtain a new certificate and, where appropriate, a
  new key before expiry
 
### Certification Store

A trust store contains trust anchors and policy. It can be managed by an
operating system, browser, application, administrator, or user.

- Removing trust is distinct from revoking an end-entity certificate
- Pinning associates an expected public key or certificate with a service.
  Application-managed pinning can reduce some CA risks but creates rotation and
  outage risks; browser HTTP Public Key Pinning (HPKP) is obsolete
 
## Public Key Infrastructure

A PKI is the collection of roles, policies, processes, hardware, and software
used to issue, validate, manage, and revoke certificates and their associated
keys.

![[Attachments/Cybersecurity/Public-Key Cryptography/Exported image 20260724141115-2.png|Alice Bob KO O Registration Certification Validati...]]

**Key Points of PKI Security**

- Identity proofing and authorization follow documented policy
- CA and RA systems, signing keys, logs, and issuance workflows are protected
- Algorithms, key sizes, certificate profiles, and validation behavior remain
  current

![[Attachments/Cybersecurity/Public-Key Cryptography/Exported image 20260724141117-3.png|KCA K X CAs private key Invalid certificate Certif...]]

### RA (Registration Authority)

Validates identity and authorization evidence for certificate requests under
the CA's policy. An RA does not itself create trust unless the CA relies on its
approval.

![[Attachments/Cybersecurity/Public-Key Cryptography/Exported image 20260724141119-4.png|Photo Card John GITREN CENTENNIAL PLAZA Jale Citig...]]

- Alice request for certificate, provided proof of identity to RA
- RA verifies identity and gives approval to CA
 
### CA (Certification Authority)

Binds a public key to a subject or other asserted identifiers by signing a
certificate under a certificate policy.

- Hierarchical structures commonly use an offline or tightly controlled root CA
  above one or more subordinate issuing CAs

![[Attachments/Cybersecurity/Public-Key Cryptography/Exported image 20260724141121-5.png|KA Digital Alices public key signature encrypt K A...]]

- A relying party accepts that binding only after successful path validation
  and application-specific identity checks
 
**CA Authority Hierarchy**  
Root CA (Level 1), Subordinate CAs (Level 2+)

![[Attachments/Cybersecurity/Public-Key Cryptography/Exported image 20260724141126-6.png|Chain of trust Start from Root CA Top down Upperle...]]

### VA (Validation Authority)

Provides certificate-status or validation services in some PKI designs. Most
TLS clients perform certificate-path validation locally and may consult OCSP
responders or CRLs; a separate Validation Authority is not mandatory.

![[Attachments/Cybersecurity/Public-Key Cryptography/Exported image 20260724141127-7.png|KO Certificate from Alice Verification Bob X . Val...]]

- Bob sends certs to VA
- VA verifies signature of certs and sends results back to Bob
 
## Digital Signature

Digital signatures provide origin authentication and integrity for signed data
when the public key is trusted and the scheme verifies. They do not provide
confidentiality.

- Signing is not “encrypting with the private key”; modern signature schemes
  hash and encode data according to scheme-specific mathematics
- A valid signature proves use of the private key, not automatically the human
  operator's intent
- Non-repudiation conclusions also depend on identity proofing, key custody,
  compromise handling, timestamps, policy, and legal context
 ![[Attachments/Cybersecurity/Public-Key Cryptography/Exported image 20260724141129-8.png|Bobs message, m Bobs private B key m,KBm Dear Alic...]]

Bob signs the message with a standardized signature algorithm and his private
key. Alice verifies the message and signature with Bob's authenticated public
key. Any change to the signed bytes causes verification to fail except with
negligible probability for a secure scheme.
 ![[Attachments/Cybersecurity/Public-Key Cryptography/Exported image 20260724141130-9.png|Bob sends digitally signed message Alice verifies ...]]

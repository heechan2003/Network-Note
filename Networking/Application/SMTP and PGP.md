---
type: concept
domain: networking
status: reviewed
aliases:
  - SMTP
  - PGP
  - Simple Mail Transport Protocol
  - Pretty Good Privacy
sources:
  - https://www.rfc-editor.org/rfc/rfc9580
---

# SMTP and Pretty Good Privacy (PGP)

## Pretty Good Privacy (PGP)

OpenPGP is a message-format standard for encryption and digital signatures,
commonly used with email and files. End-to-end security depends on correct key
validation, endpoint security, and metadata handling.

- OpenPGP keys can be validated through a web of trust, direct verification,
  organizational policy, or another trust model

![[Attachments/Networking/SMTP and PGP/Exported image 20260724140631-0.png|KA KAHm Ks m H. KA . Ks. m Internet Ks K B. KBKs K...]]  

### PGP Software

- Creates or imports public/private key material; modern OpenPGP supports
  algorithms including Ed25519 signatures and X25519 encryption as well as
  compatible RSA keys
- Private key password protected
- Digital signatures hash the signed data and use the signer's private key.
  MD5 is obsolete and is not a current OpenPGP recommendation.
 
### Operation

1. Alice hashes the message and creates a digital signature with her private
   signing key
2. OpenPGP generates a random session key and encrypts the message and
   signature using symmetric authenticated encryption
3. It protects the session key for Bob using Bob's public encryption key
4. Bob uses his private key to recover the session key, decrypts the message,
   and verifies Alice's signature using her authenticated public key

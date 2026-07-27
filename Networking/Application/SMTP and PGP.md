---
type: concept
domain: networking
status: imported
aliases:
  - SMTP
  - PGP
  - Simple Mail Transport Protocol
  - Pretty Good Privacy
---

# SMTP and Pretty Good Privacy (PGP)

## Pretty Good Privacy (PGP)

End to End encryption for mail service

- PGP key cerified by Web of Trust

![[Attachments/Networking/SMTP and PGP/Exported image 20260724140631-0.png|KA KAHm Ks m H. KA . Ks. m Internet Ks K B. KBKs K...]]  

### PGP Software

- Creates public / private key for user (RSA)
- Private key password protected
- Digitally sign message: MD5 or SHA
 
### Operation

1. Alice uses SHA-3 to calculate hash and encrypt it with private key
2. Concatenates message with newly encrypted hash value / content encrypted with a shared key Ks
3. Uses Bob's public key to encrypt Ks so that only Bob can decrypt with private key and obtain Ks
4. Sends output of step-2 and step-3 to Bob

---
type: concept
domain: cybersecurity
status: reviewed
aliases:
  - Authentication Protocol Overview
---

# Authentication Protocols
The `ap` examples below are conceptual teaching protocols

## AP 1.0
A claimed identity alone provides no authentication
![[Attachments/Cybersecurity/Authentication Protocols/Exported image 20260724141216-0.png|I am Alice I am Alice]] 
 
## AP 2.0
A source IP address is not reliable identity evidence and can be spoofed or  obtained by an attacker
![[Attachments/Cybersecurity/Authentication Protocols/Exported image 20260724141220-1.png|Alices IP address I am Alice I am Alice Alices IP ...]]
 
## AP 3.0
Encrypting or hashing a reusable response is insufficient if an attacker can  record and replay it
![[Attachments/Cybersecurity/Authentication Protocols/Exported image 20260724141222-2.png|Alices Alices IP addr password Im Alice OK Playbac...]]
 
## AP 4.0
A fresh nonce and a shared symmetric key can provide challenge-response  authentication when the construction is secure and replay is rejected
![[Attachments/Cybersecurity/Authentication Protocols/Exported image 20260724141224-3.png|Alice Bob I am Alice Nonce KABNonce Alice is live,...]]

## AP 5.0
Nonces and public-key cryptography avoid a pre-shared secret, but the public  key must itself be authenticated
![[Attachments/Cybersecurity/Authentication Protocols/Exported image 20260724141225-4.png|I am Alice R KA R Send me your public key KA Bob c...]]
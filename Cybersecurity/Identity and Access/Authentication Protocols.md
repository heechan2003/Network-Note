---
type: concept
domain: cybersecurity
status: imported
aliases:
  - Authentication Protocol Overview
---

# Authentication Protocols

The `ap` examples below are conceptual teaching protocols, not deployed
standards. They illustrate why declarations, source addresses, reusable
passwords, nonces, and unauthenticated public keys provide progressively
different security properties.

## AP 1.0

![[Attachments/Cybersecurity/Authentication Protocols/Exported image 20260724141216-0.png|I am Alice I am Alice]]

- A claimed identity alone provides no authentication.
 
## AP 2.0

![[Attachments/Cybersecurity/Authentication Protocols/Exported image 20260724141220-1.png|Alices IP address I am Alice I am Alice Alices IP ...]]

- A source IP address is not reliable identity evidence and can be spoofed or
  obtained by an attacker.
 
## AP 3.0

![[Attachments/Cybersecurity/Authentication Protocols/Exported image 20260724141222-2.png|Alices Alices IP addr password Im Alice OK Playbac...]]

- Encrypting or hashing a reusable response is insufficient if an attacker can
  record and replay it.
 
## AP 4.0

![[Attachments/Cybersecurity/Authentication Protocols/Exported image 20260724141224-3.png|Alice Bob I am Alice Nonce KABNonce Alice is live,...]]

- A fresh nonce and a shared symmetric key can provide challenge-response
  authentication when the construction is secure and replay is rejected.
 
## AP 5.0

![[Attachments/Cybersecurity/Authentication Protocols/Exported image 20260724141225-4.png|I am Alice R KA R Send me your public key KA Bob c...]]

- Nonces and public-key cryptography avoid a pre-shared secret, but the public
  key must itself be authenticated.
 
### Person-in-the-Middle Attack

![[Attachments/Cybersecurity/Authentication Protocols/Exported image 20260724141227-5.png|Alice I am Alice Eve I am Alice 1 Bob R R KA R KTE...]]

**Encryption in Practice**

![[Attachments/Cybersecurity/Authentication Protocols/Exported image 20260724141228-6.png|m Hey, I want to send you a document. Send Request...]]

- A sender can protect a randomly generated session key with the recipient's
  authenticated public-encryption key, then use an authenticated symmetric
  cipher for the data
- Public-key encryption alone does not authenticate the sender, and replacing
  an unauthenticated public key enables an active intermediary
 
**Problem**

![[Attachments/Cybersecurity/Authentication Protocols/Exported image 20260724141230-7.png|Scenario A 1. Mallroy intercepts KA encrypted with...]]

**Solution continued from above Diagram**

![[Attachments/Cybersecurity/Authentication Protocols/Exported image 20260724141234-8.png|Possible Solution Alice send her public key KA and...]]

**Problem**

![[Attachments/Cybersecurity/Authentication Protocols/Exported image 20260724141236-9.png|Scenario B 1. Mallroy intercepts the encrypted has...]]

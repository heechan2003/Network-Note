---
type: concept
domain: cybersecurity
status: imported
aliases:
  - Authentication Protocol Overview
---

# Authentication Protocols

## ap 1.0

![[Attachments/Cybersecurity/Authentication Protocols/Exported image 20260724141216-0.png|I am Alice I am Alice]]

- Compromised with simple declaration
 
## ap 2.0

![[Attachments/Cybersecurity/Authentication Protocols/Exported image 20260724141220-1.png|Alices IP address I am Alice I am Alice Alices IP ...]]

- Spoof packet with Alice's IP address
 
## ap 3.0

![[Attachments/Cybersecurity/Authentication Protocols/Exported image 20260724141222-2.png|Alices Alices IP addr password Im Alice OK Playbac...]]

- 3.1: Encrypted secret password, can also be recorded and playback
 
## ap 4.0

![[Attachments/Cybersecurity/Authentication Protocols/Exported image 20260724141224-3.png|Alice Bob I am Alice Nonce KABNonce Alice is live,...]]

- Shared symmetric secret key
 
## ap 5.0

![[Attachments/Cybersecurity/Authentication Protocols/Exported image 20260724141225-4.png|I am Alice R KA R Send me your public key KA Bob c...]]

- nonce, public key cryptography
 
### PiTM (Person in the middle attack)

![[Attachments/Cybersecurity/Authentication Protocols/Exported image 20260724141227-5.png|Alice I am Alice Eve I am Alice 1 Bob R R KA R KTE...]]

**Encryption in Practice**

![[Attachments/Cybersecurity/Authentication Protocols/Exported image 20260724141228-6.png|m Hey, I want to send you a document. Send Request...]]

- Exchange session (symmetric) key with Asymmetric encryption
    - Alice holds symmetric key, Bob holds public encryption key, private decryption key
 
**Problem**

![[Attachments/Cybersecurity/Authentication Protocols/Exported image 20260724141230-7.png|Scenario A 1. Mallroy intercepts KA encrypted with...]]

**Solution continued from above Diagram**

![[Attachments/Cybersecurity/Authentication Protocols/Exported image 20260724141234-8.png|Possible Solution Alice send her public key KA and...]]

**Problem**

![[Attachments/Cybersecurity/Authentication Protocols/Exported image 20260724141236-9.png|Scenario B 1. Mallroy intercepts the encrypted has...]]

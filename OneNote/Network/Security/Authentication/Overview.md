## ap 1.0

![I am Alice I am Alice](Exported%20image%2020260724141216-0.png)

- Compromised with simple declaration
 
## ap 2.0

![Alices IP address I am Alice I am Alice Alices IP ...](Exported%20image%2020260724141220-1.png)

- Spoof packet with Alice's IP address
 
## ap 3.0

![Alices Alices IP addr password Im Alice OK Playbac...](Exported%20image%2020260724141222-2.png)

- 3.1: Encrypted secret password, can also be recorded and playback
 
## ap 4.0

![Alice Bob I am Alice Nonce KABNonce Alice is live,...](Exported%20image%2020260724141224-3.png)

- Shared symmetric secret key
 
## ap 5.0

![I am Alice R KA R Send me your public key KA Bob c...](Exported%20image%2020260724141225-4.png)

- nonce, public key cryptography
 
### PiTM (Person in the middle attack)

![Alice I am Alice Eve I am Alice 1 Bob R R KA R KTE...](Exported%20image%2020260724141227-5.png)  

**Encryption in Practice**

![m Hey, I want to send you a document. Send Request...](Exported%20image%2020260724141228-6.png)

- Exchange session (symmetric) key with Asymmetric encryption
    - Alice holds symmetric key, Bob holds public encryption key, private decryption key
 
**Problem**

![Scenario A 1. Mallroy intercepts KA encrypted with...](Exported%20image%2020260724141230-7.png)  

**Solution continued from above Diagram**

![Possible Solution Alice send her public key KA and...](Exported%20image%2020260724141234-8.png)  

**Problem**

![Scenario B 1. Mallroy intercepts the encrypted has...](Exported%20image%2020260724141236-9.png)
# Transport Layer Security

Security services at the transport layer that could relieve each application from the burden of taking care of security itself

- Shim layer between Transport layers and application in form of Secure Socket Layer
- CIA Triad Secured
 
## SSL (Secure Socket Layer)

Widely deployed security protocol supported by almost all web browser, web servers, https

- Plays the role of session layer in original OSI stack / Maintains a lot of state of security information
- Confidentiality: Symmetric Encryption
- Integrity: MAC (Hashing)
- Authentication: Certification, PKI

![SSL SSL Change Handshake Cipher Spec SSL Alert HTT...](Exported%20image%2020260724103816-0.png)  

### Handshake

Server Authentication, Negotiation (Agree on Crypto Algorithm), Establish Keys, Client authentication

- Must settle four protocols for Key Exchange, Authentication, Encryption, Hashing
- Overview

![You are screen sharing Stop Share Client Hello Ver...](Exported%20image%2020260724103817-1.png)  

Client sends list of cipher suites, hash functions it supports along with client nonce

![You are screen sharing Stop Share Client Hello e V...](Exported%20image%2020260724103820-2.png)  

Server chooses best cipher suite from list, sends back: choice + digital cert + server nonce

![You are screen sharing Stop Share Client Hello e V...](Exported%20image%2020260724103822-3.png) ![Ver. Rand Sess. ID Ciphers Ext. Server Hello Certi...](Exported%20image%2020260724103828-4.png)  

Client verifies certificate, Initiates Client key exchange, generates a starting secret (pre_master_secret) sends it to server

![Client Key Exchange You are screen sharing Stop Sh...](Exported%20image%2020260724103830-5.png)  

Client, server independently compute the Master Secret from pre_master_secret and two nonces  
Master Secret is used to derive multiple session keys (Encryption and Integrity), Both side send a message notifying the other that all future messages will be encrypted with new session keys

1. Client Encryption Key: Session key for data encryption from client to server
2. Server Encryption Key: Session key for data encryption from server to client
3. Client MAC key: Session MAC key for data integrity
4. Server MAC key: Session MAC key for data integrity

![Client Key Exchange You are screen sharing Stop Sh...](Exported%20image%2020260724103831-6.png)  

Both sides sends a final message containing a hash (HMAC) of the entire handshake, if hashes match it proves handshake wasn't tampered by third party

- Prove both parties that the other party has the correct session keys

![Finished XI Encrypted Verification Handshake Finis...](Exported%20image%2020260724103833-7.png) ![You are screen sharing Stop Share Finished XC Encr...](Exported%20image%2020260724103835-8.png)  

## TLS 1.2

Introduced support for modern ciphers (AES-GCM, SHA-256)

- Client Server negotiation for algorithm / Allows weak ciphers too
- Overall Handshake flow remains
 
## TLS 1.3

Disallows use of old cipher suites (RSA, CBC, SHA-1, MD5, DES, 3DES)

- Version negotiation removed
- Recommends Encrypt-then-MAC
- 1-RTT / Key Exchange happens immediately in the first message

![Plaintext Plaintext Plaintext Key Encryption Kev1 ...](Exported%20image%2020260724103836-9.png)
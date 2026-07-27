---
type: concept
domain: networking
status: imported
aliases:
  - TLS
  - Transport Layer Security
---

# Transport Layer Security (TLS)

Security services at the transport layer that could relieve each application from the burden of taking care of security itself

- Shim layer between Transport layers and application in form of Secure Socket Layer
- CIA Triad Secured
 
## SSL (Secure Socket Layer)

Widely deployed security protocol supported by almost all web browser, web servers, https

- Plays the role of session layer in original OSI stack / Maintains a lot of state of security information
- Confidentiality: Symmetric Encryption
- Integrity: MAC (Hashing)
- Authentication: Certification, PKI

![[Attachments/Networking/Transport Layer Security (TLS)/Exported image 20260724103816-0.png|SSL SSL Change Handshake Cipher Spec SSL Alert HTT...]]  

### Handshake

Server Authentication, Negotiation (Agree on Crypto Algorithm), Establish Keys, Client authentication

- Must settle four protocols for Key Exchange, Authentication, Encryption, Hashing
- Overview

![[Attachments/Networking/Transport Layer Security (TLS)/Exported image 20260724103817-1.png|You are screen sharing Stop Share Client Hello Ver...]]  

Client sends list of cipher suites, hash functions it supports along with client nonce

![[Attachments/Networking/Transport Layer Security (TLS)/Exported image 20260724103820-2.png|You are screen sharing Stop Share Client Hello e V...]]  

Server chooses best cipher suite from list, sends back: choice + digital cert + server nonce

![[Attachments/Networking/Transport Layer Security (TLS)/Exported image 20260724103822-3.png|You are screen sharing Stop Share Client Hello e V...]] ![[Attachments/Networking/Transport Layer Security (TLS)/Exported image 20260724103828-4.png|Ver. Rand Sess. ID Ciphers Ext. Server Hello Certi...]]  

Client verifies certificate, Initiates Client key exchange, generates a starting secret (pre_master_secret) sends it to server

![[Attachments/Networking/Transport Layer Security (TLS)/Exported image 20260724103830-5.png|Client Key Exchange You are screen sharing Stop Sh...]]  

Client, server independently compute the Master Secret from pre_master_secret and two nonces  
Master Secret is used to derive multiple session keys (Encryption and Integrity), Both side send a message notifying the other that all future messages will be encrypted with new session keys

1. Client Encryption Key: Session key for data encryption from client to server
2. Server Encryption Key: Session key for data encryption from server to client
3. Client MAC key: Session MAC key for data integrity
4. Server MAC key: Session MAC key for data integrity

![[Attachments/Networking/Transport Layer Security (TLS)/Exported image 20260724103831-6.png|Client Key Exchange You are screen sharing Stop Sh...]]  

Both sides sends a final message containing a hash (HMAC) of the entire handshake, if hashes match it proves handshake wasn't tampered by third party

- Prove both parties that the other party has the correct session keys

![[Attachments/Networking/Transport Layer Security (TLS)/Exported image 20260724103833-7.png|Finished XI Encrypted Verification Handshake Finis...]] ![[Attachments/Networking/Transport Layer Security (TLS)/Exported image 20260724103835-8.png|You are screen sharing Stop Share Finished XC Encr...]]  

## TLS 1.2

Introduced support for modern ciphers (AES-GCM, SHA-256)

- Client Server negotiation for algorithm / Allows weak ciphers too
- Overall Handshake flow remains
 
## TLS 1.3

Disallows use of old cipher suites (RSA, CBC, SHA-1, MD5, DES, 3DES)

- Version negotiation removed
- Recommends Encrypt-then-MAC
- 1-RTT / Key Exchange happens immediately in the first message

![[Attachments/Networking/Transport Layer Security (TLS)/Exported image 20260724103836-9.png|Plaintext Plaintext Plaintext Key Encryption Kev1 ...]]

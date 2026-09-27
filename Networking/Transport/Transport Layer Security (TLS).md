---
type: concept
domain: networking
status: reviewed
aliases:
  - TLS
  - Transport Layer Security
sources:
  - https://www.rfc-editor.org/rfc/rfc8446
  - https://www.rfc-editor.org/rfc/rfc8996
---

# Transport Layer Security (TLS)
TLS protects application data in transit by providing confidentiality,
integrity, and peer authentication. It normally runs above a reliable transport
such as [[Networking/Transport/Transmission Control Protocol (TCP)|TCP]]; [[Networking/Transport/QUIC|QUIC]] integrates TLS 1.3 with its transport handshake.
- TLS does not provide availability and does not make an application secure by itself
- Authentication is commonly server-only, although applications can also use client certificates

## SSL and Legacy TLS
SSL 2.0 and SSL 3.0 are obsolete and must not be used. TLS 1.0 and TLS 1.1 are
also deprecated. Modern deployments should use TLS 1.2 or TLS 1.3 with suitable
algorithms and certificate validation.
- Confidentiality: symmetric authenticated encryption
- Integrity: authenticated encryption detects modification
- Authentication: certificates and public-key cryptography commonly authenticate the server

![[Attachments/Networking/Transport Layer Security (TLS)/Exported image 20260724103816-0.png|SSL SSL Change Handshake Cipher Spec SSL Alert HTT...]]  

### Historical TLS 1.2 RSA Handshake
The diagrams below illustrate a historical TLS 1.2 handshake using RSA key
transport and separate encryption/MAC keys. This is not the TLS 1.3 handshake
and should not be used as a current deployment recommendation.
- Negotiates protocol parameters, authenticates peers as configured, and establishes shared traffic keys
- Overview

![[Attachments/Networking/Transport Layer Security (TLS)/Exported image 20260724103817-1.png|You are screen sharing Stop Share Client Hello Ver...]]  

The client sends a ClientHello containing a random value, supported cipher
suites, and extensions.

![[Attachments/Networking/Transport Layer Security (TLS)/Exported image 20260724103820-2.png|You are screen sharing Stop Share Client Hello e V...]]  

The server selects compatible parameters and returns a ServerHello, its random
value, and—in this authenticated RSA example—its certificate.

![[Attachments/Networking/Transport Layer Security (TLS)/Exported image 20260724103822-3.png|You are screen sharing Stop Share Client Hello e V...]] ![[Attachments/Networking/Transport Layer Security (TLS)/Exported image 20260724103828-4.png|Ver. Rand Sess. ID Ciphers Ext. Server Hello Certi...]]  

The client validates the certificate and hostname, generates a premaster secret,
encrypts it with the server's RSA public key, and sends it in ClientKeyExchange.

![[Attachments/Networking/Transport Layer Security (TLS)/Exported image 20260724103830-5.png|Client Key Exchange You are screen sharing Stop Sh...]]  

Both peers derive the same master secret from the premaster secret and the two
random values, then derive directional traffic-protection keys. With non-AEAD
cipher suites, distinct MAC keys are also derived.

1. Client Encryption Key: Session key for data encryption from client to server
2. Server Encryption Key: Session key for data encryption from server to client
3. Client MAC key: Session MAC key for data integrity
4. Server MAC key: Session MAC key for data integrity

![[Attachments/Networking/Transport Layer Security (TLS)/Exported image 20260724103831-6.png|Client Key Exchange You are screen sharing Stop Sh...]]  

Each peer sends authenticated Finished verification data derived from the
handshake transcript and master secret. Successful verification confirms that
the peer derived the same secret and that the transcript was not modified.

![[Attachments/Networking/Transport Layer Security (TLS)/Exported image 20260724103833-7.png|Finished XI Encrypted Verification Handshake Finis...]] ![[Attachments/Networking/Transport Layer Security (TLS)/Exported image 20260724103835-8.png|You are screen sharing Stop Share Finished XC Encr...]]  

## TLS 1.2
TLS 1.2 supports modern AEAD cipher suites such as AES-GCM, but it also permits
legacy suites. Secure configuration must disable obsolete algorithms and key
exchanges.
- The exact handshake depends on the selected cipher suite; ephemeral Diffie-Hellman suites provide forward secrecy, unlike static RSA key transport

## TLS 1.3
TLS 1.3 removes static RSA key exchange, CBC suites, and many legacy algorithms.
Its cipher suites use AEAD; signatures and key exchange are negotiated
separately.
- Version negotiation remains and uses the `supported_versions` extension
- A full handshake normally completes in one round trip
- Resumed sessions may send 0-RTT early data, but that data is replayable and must be limited to operations safe under replay

![[Attachments/Networking/Transport Layer Security (TLS)/Exported image 20260724103836-9.png|Plaintext Plaintext Plaintext Key Encryption Kev1 ...]]

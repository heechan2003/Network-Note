---
type: concept
domain: cybersecurity
status: reviewed
aliases:
  - Port-based Network Access Control (IEEE 802.1X)
  - PNAC
sources:
  - https://1.ieee802.org/security/802-1x/
  - https://www.rfc-editor.org/rfc/rfc3748
  - https://www.rfc-editor.org/rfc/rfc9190
---

# IEEE 802.1X Port-Based Network Access Control

IEEE 802.1X controls access through IEEE 802 LAN ports. It uses EAP over LAN
(EAPOL) between a peer and an authenticator and can support authorization,
key-management, and MACsec or Wi-Fi security integration.

- A supplicant authenticates through the switch or AP controlling its logical
  port; physical proximity alone is neither the identity nor the security
  boundary
- Posture assessment or remediation can be integrated by a product, but it is
  not the definition of 802.1X
 
## Entities

3-party communication

![[Attachments/Cybersecurity/IEEE 802.1X Port-Based Network Access Control/Exported image 20260724141247-0.png|W.Device Supplicant Authenticator AP RADIUS Auth. ...]]

### Supplicant

The peer seeking network access, commonly implemented by supplicant software on
an endpoint.

- Uses EAP
- Ordinary controlled-port traffic is restricted until authorization, although
  deployments can provide limited pre-authentication or remediation access
 
### Authenticator

Device that provides access to the network (AP/Switch)

- Acts as a relay between supplicant and AS
- The uncontrolled port carries authentication/key-management traffic needed
  to establish access; the controlled port carries authorized data
- In a common pass-through design, the authenticator is also a RADIUS client
  with a protected shared secret or secured RADIUS transport to the backend
 
### Authentication Server (AS)

The EAP server verifies the selected EAP method and returns success, failure,
and authorization attributes. It is commonly reached over RADIUS. The server
can consult identity stores such as LDAP or Active Directory, but those stores
are not themselves the 802.1X authentication server protocol.
 
## EAP (Extensible Authentication Protocol)

EAP is a framework that carries authentication methods; EAP is not itself one
credential algorithm. IEEE 802.1X uses EAPOL on the access LAN, while EAP is
also used by other link technologies.

![[Attachments/Cybersecurity/IEEE 802.1X Port-Based Network Access Control/Exported image 20260724141248-1.png|Supplicant Authenticator Authentication server 1. ...]] ![[Attachments/Cybersecurity/IEEE 802.1X Port-Based Network Access Control/Exported image 20260724141250-2.png|Client authenticates Multiple message exchanged ba...]]

1. On Wi-Fi, the station first associates at Layer 2; wired Ethernet does not
   use 802.11 association.
2. The controlled port initially restricts ordinary data. Either side can
   initiate EAPOL, and the authenticator requests an identity.
3. The peer sends an EAP-Response/Identity. Privacy behavior depends on the EAP
   method; legacy outer identities can be visible.
4. In a pass-through deployment, the authenticator carries EAP messages inside
   RADIUS Access-Request/Access-Challenge exchanges.
5. The peer and EAP server complete the selected EAP method. The authenticator
   relays rather than decrypting an end-to-end TLS tunnel.

**Authentication Method Specific Message Exchange**

1. On success, the EAP method exports keying material when it is a key-generating
   method. RADIUS can transport derived keying material to the authenticator in
   protected attributes; describing this simply as sending a PMK is
   Wi-Fi-specific.
2. The authenticator forwards EAP-Success and applies authorization policy.
3. Wi-Fi then uses the 802.11 four-way handshake to confirm and install
   link-encryption keys. Ordinary wired 802.1X has no Wi-Fi four-way handshake;
   MACsec deployments use MKA instead.
4. The controlled port is authorized according to policy, after which the
   endpoint can use services such as DHCP.
 
**EAP pass-through:** The authenticator relays EAP between the supplicant and
backend EAP server. A tunneled EAP method terminates at the supplicant and EAP
server, not at the AP merely because frames have crossed the radio link.
 
**Backend protection:** Classic RADIUS uses a shared secret to authenticate
parts of the exchange, but this is not equivalent to strong mutual TLS identity
validation. Protect RADIUS transport and validate EAP-server certificates at
the supplicant.
 
### LEAP (Lightweight EAP)

Clients provide a username and password to authenticate, mutual authentication is provided by both client and the server sending a challenge phrase to each other

- Dynamic WEP keys used, changed frequently
- Obsolete and vulnerable to offline password attacks; do not deploy
- Developed by Cisco

![[Attachments/Cybersecurity/IEEE 802.1X Port-Based Network Access Control/Exported image 20260724141255-3.png|Challenge phrases Encrypted challenge phrases II O...]]

### EAP-FAST (EAP Flexible Authentication via Secure Tunneling)

- Developed by Cisco
- Uses a Protected Access Credential (PAC) or certificate-based provisioning to
  establish a protected tunnel between peer and EAP server
- Security depends on PAC provisioning, server validation, inner method, and
  current TLS/platform support

![[Attachments/Cybersecurity/IEEE 802.1X Port-Based Network Access Control/Exported image 20260724141256-4.png|1. PAC provisioning 2. Encrypted TLS Tunnel 3. Aut...]]

### PEAP (Protected EAP)

PEAP establishes a TLS tunnel to the EAP server and carries an inner
authentication method.

- The client must validate the server certificate and expected server name
- PEAP-MSCHAPv2 remains common but relies on password-based MSCHAPv2 and is
  vulnerable when clients accept rogue-server certificates; prefer a
  phishing-resistant certificate-based method where feasible

![[Attachments/Cybersecurity/IEEE 802.1X Port-Based Network Access Control/Exported image 20260724141257-5.png|1. Digital certificate 2. Encrypted TLS Tunnel 3. ...]]

**PEAP Message Exchange / Authentication**

![[Attachments/Cybersecurity/IEEE 802.1X Port-Based Network Access Control/Exported image 20260724141259-6.png|6. EAPRequestStartPEAP 7. Server Certificate TLSba...]] ![[Attachments/Cybersecurity/IEEE 802.1X Port-Based Network Access Control/Exported image 20260724141301-7.png|9. EAPRequestIdentity 10. EAPResponseIdentity real...]]

1. Server sends digital certificate for the client to verify
2. TLS tunnel established between supplicant and AS once verified
3. AS request Supplicant's inner Identity
4. Supplicant replies with its true username (protected by TLS tunnel)
5. The configured inner method runs inside the tunnel. For MSCHAPv2 this is a
   password-based challenge-response exchange, not merely a password hash.
6. Tunnel Teardown
 
### EAP-TLS (EAP Transport Layer Security)

EAP-TLS uses client and server certificates for mutual authentication and
exports keying material. EAP-TLS with TLS 1.3 is specified by RFC 9190.

- Correct certificate issuance, private-key protection, server-name
  validation, revocation handling, and authorization policy are essential
- It is generally phishing-resistant when correctly configured, but no EAP
  method is automatically secure under misissued certificates or weak endpoint
  controls

![[Attachments/Cybersecurity/IEEE 802.1X Port-Based Network Access Control/Exported image 20260724141302-8.png|1. Digital Certificates 2. Encrypted TLS Tunnel 00...]]

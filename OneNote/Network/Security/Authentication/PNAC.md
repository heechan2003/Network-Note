# Port-based Network Access Control (IEEE 802.1X)

Used to limit network access for clients connected to a LAN or WAN until they authenticate Prevents clients from arbitrarily connecting to the network without state remediation (process of identifying and fixing vulnerabilities or breaches in the computer system)

- Port Based: User must authenticate to switch/AP they are physically connected to
 
## Entities

3-party communication

![W.Device Supplicant Authenticator AP RADIUS Auth. ...](Exported%20image%2020260724141247-0.png)  

### Supplicant

### Device that wants to connect to the network

- Uses EAP
- Can't use higher layer protocols until verified
 
### Authenticator

### Device that provides access to the network (AP/Switch)

- Acts as a relay between supplicant and AS
- Two Virtual Ports
    - Uncontrolled: Allows EAP authentication traffic
    - Controlled: Only Authenticated traffic
- Configure shared secret with AS
 
### Authentication Server (AS)

### The device that receives client credentials and permit/denies access

- Kerberos, LDAP or AD
 
## EAP (Extensible Authentication Protocol)

Authentication Protocol / Defines standard set of authentication functions used by various EAP methods

- Operates on IEEE 802.1X Mostly but not restricted to

![Supplicant Authenticator Authentication server 1. ...](Exported%20image%2020260724141248-1.png) ![Client authenticates Multiple message exchanged ba...](Exported%20image%2020260724141250-2.png)

1. 802.11 Association: Supplicant establishes basic layer 2 LAN/WLAN connection with authenticator
2. Port Blocked: 802.1X controlled port blocked (Only allow EAP authentication traffic to pass through uncontrolled port)
    1. EAPOL-Start frame sent from Supplicant to Authenticator
3. Authenticator responds with EAP-Request/Identity
4. Outer Identity Response: Supplicant sends EAP-Response/Identity in clear text
5. RADIUS Relay: Authenticator takes EAP response, encapsulates to RADIUS-Access-Request, forwards to AS
6. AS replies with RADIUS-Access-Challenge proposing authentication method (e.g. EAP-PEAP)
7. Authenticator relays EAP-Challenge-Request/Authentication method to Supplicant
8. Supplicant EAP-Challenge-response/Authentication method to Authenticator
9. Authenticator RADIUS-access-request/Authentication method to fix on method

**Authentication Method Specific Message Exchange**

1. AS sends RADIUS-Accept-Accept to authenticatore including Pairwise Master Key (PMK)
2. Authenticator forwards EAP-Success
3. 4-way handshake (Supplicant and Authenticator) generating dynamic, temoral keys used to encrypt actual data traffic
4. 802.1X Controlled Port unblocked (Supplicant can request IP addr via DHCP)
 
**EAP Passthrough**

- Layer 2 security Meachanism
- being decrypted after it has been transmitted over the air
 
**EAP Validation**

- Authenticator and Authentication server validates each other through shared secret
 
### LEAP (Lightweight EAP)

Clients provide a username and password to authenticate, mutual authentication is provided by both client and the server sending a challenge phrase to each other

- Dynamic WEP keys used, changed frequently
- Not secure
- Developed by Cisco

![Challenge phrases Encrypted challenge phrases II O...](Exported%20image%2020260724141255-3.png)  

### EAP-FAST (EAP Flexbile Authentication via Secure Tunneling)

- Developed by Cisco
- A PAC (Protected Access Credential) generated and passed from server to the client
- secure TLS tunnel established between client and authentication server
- Client and Server communicate further in tunnel to authenticate/authorize client

![1. PAC provisioning 2. Encrypted TLS Tunnel 3. Aut...](Exported%20image%2020260724141256-4.png)  

### PEAP (Protected EAP)

### Like EAP-FAST, PEAP establishes secure TLS tunnel

- Client Uses AS Digital Certificate to authenticate the server
- Client must be authenticate through tunnel as well ie. MS-CHAP (Microsoft Challenge-Handshake Authentication Protocol)

![1. Digital certificate 2. Encrypted TLS Tunnel 3. ...](Exported%20image%2020260724141257-5.png)  

**PEAP Message Exchange / Authentication**

![6. EAPRequestStartPEAP 7. Server Certificate TLSba...](Exported%20image%2020260724141259-6.png) ![9. EAPRequestIdentity 10. EAPResponseIdentity real...](Exported%20image%2020260724141301-7.png)

1. Server sends digital certificate for the client to verify
2. TLS tunnel established between supplicant and AS once verified
3. AS request Supplicant's inner Identity
4. Supplicant replies with its true username (protected by TLS tunnel)
5. Challenge/Response: AS issues cryptographic challenge, Supplicant responds with a hashed version of its password (proving that it has correct credentials)
6. Tunnel Teardown
 
### EAP-TLS (EAP Transport Layer Security)

Every Client also has digital certificate, Client and Server authenticates each other with digital certificates

- Hard to Implement / Most Secure

![1. Digital Certificates 2. Encrypted TLS Tunnel 00...](Exported%20image%2020260724141302-8.png)
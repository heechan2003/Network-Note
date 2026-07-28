---
type: concept
domain: cybersecurity
status: reviewed
aliases:
  - Wi-Fi Protected Access
  - WPA
sources:
  - https://www.wi-fi.org/discover-wi-fi/security
---

# Wi-Fi Protected Access (WPA)

WPA, WPA2, and WPA3 are Wi-Fi Alliance certification generations built on IEEE
802.11 security mechanisms. Certification requirements and optional suites
vary by generation and program release.

- **Personal mode:** WPA/WPA2-Personal commonly uses one shared passphrase
  (8–63 ASCII characters) from which a 256-bit PSK/PMK is derived, or a raw
  64-hex-digit PSK. WPA3-Personal uses SAE instead of the WPA2 PSK exchange.
- **Enterprise mode:** Uses IEEE 802.1X/EAP, commonly with a RADIUS backend.
  Security depends on the EAP method and certificate validation.

![[Attachments/Cybersecurity/Wi-Fi Protected Access (WPA)/Exported image 20260724141405-0.png|Encryption Authentication WPAPersonal TKIP PSK WPA...]]

**MIC (Message Integrity Code):** An authentication tag used to detect forged
or modified frames. Its inputs depend on the cipher suite; the WPA/TKIP Michael
MIC covers selected address, priority, and data fields, not a generic timestamp.

![[Attachments/Cybersecurity/Wi-Fi Protected Access (WPA)/Exported image 20260724141406-1.png|GMK 128 bits GMK 128 bits GTK 256 bits GTK 128 bit...]]

## GTK (Group Temporal Key)

Group key shared with all authenticated clients of AP.

- Protects broadcast and multicast data sent by the AP
- Derived from GMK (Group Master Key)
- A client protects an uplink unicast frame with its pairwise key. The AP can
  then send group-addressed downlink traffic protected with the GTK. Group
  frames normally are not individually acknowledged; data rate policy is
  implementation/configuration-dependent.

## WPA

### TKIP (Temporal Key Integrity Protocol)

Legacy transition design for WEP-era hardware. TKIP is obsolete and must not be
used in current deployments.

**Confidentiality:** A key-mixing function and 48-bit sequence counter derive
per-packet RC4 keying material.
**Integrity:** MIC

![[Attachments/Cybersecurity/Wi-Fi Protected Access (WPA)/Exported image 20260724141408-2.png|WPA Personal TKIP Keys and keys everywhere PSK Pas...]]

### Four-Way Handshake

Confirms that the station and AP possess the PMK and derives/installs fresh
pairwise keys. It runs after authentication, including on a new association or
key transition.

1. In WPA2-Personal, both sides obtain the PMK from the configured PSK;
   802.1X deployments derive/export it through the EAP exchange.
2. Message 1 carries the AP nonce (ANonce).
3. The client generates SNonce, derives the PTK from the PMK, nonces, and MAC
   addresses, and sends SNonce plus a MIC in message 2.
4. The AP derives the same PTK. Message 3 instructs key installation and can
   carry the GTK encrypted under the PTK's key-encryption key; its MIC uses the
   PTK's key-confirmation key.
5. Message 4 acknowledges successful processing.

![[Attachments/Cybersecurity/Wi-Fi Protected Access (WPA)/Exported image 20260724141409-3.png|TEK 4way Handshake TMK Hash Encryption Key Per Fra...]]
![[Attachments/Cybersecurity/Wi-Fi Protected Access (WPA)/Exported image 20260724141412-4.png|WEP IV extended to 48bit IV Reuse 100 years for re...]]

## WPA2

### CCMP (Counter Mode with Cipher Block Chaining Message Authentication Protocol)

Mandatory baseline data protection for WPA2 certification, subject to program
version and device role. Some deployments also negotiate other suites.

- CCMP instantiates AES-CCM, an AEAD construction combining CTR-mode
  encryption with CBC-MAC authentication

**Confidentiality:** AES counter-mode encryption. Security depends on unique
packet numbers/nonces, protected keys, correct implementation, and adequate
tag length; it should not be called universally “the most secure protocol.”

![[Attachments/Cybersecurity/Wi-Fi Protected Access (WPA)/Exported image 20260724141417-5.png|Nonce Counter C1 Increment counter Key AES Encrypt...]]

**Integrity:** CBC-MAC (Cipher Block Chaining Message Authentication Code) used as MIC.

- Plaintext block with additional data to AES CBC mode, Last step produces MAC ensuring authentication and integrity

## WPA3

- WPA3-Personal uses SAE; WPA3-Enterprise uses IEEE 802.1X/EAP
- CCMP remains supported and GCMP is used by selected higher-security or
  performance suites; WPA3 does not universally mean GCMP
- Protected Management Frames (PMF) are required and protect selected robust
  management frames against forgery and replay, not against eavesdropping
  - SA Query Timeout: used in PMF to verify client's security association
- SAE provides forward secrecy for the personal-authentication exchange when
  correctly implemented; session keys are fresh, but endpoint compromise and
  resumption/roaming details still matter

### GCMP (Galois/Counter Mode Protocol)

AEAD mode based on AES-GCM. It can offer high throughput on suitable hardware,
but is not inherently “more secure” than correctly used CCMP. Nonce reuse is
catastrophic.

- Higher Data Throughput

**Confidentiality (Encryption):** AES
**Integrity:** GMAC (Galois Message Authentication Code) used as a MIC

### SAE (Simultaneous Authentication of Equals)

Password-authenticated key exchange based on the Dragonfly family. SAE derives
a high-entropy PMK while resisting passive offline dictionary attacks; it does
not turn a weak password into a strong one or prevent online guessing.

![[Attachments/Cybersecurity/Wi-Fi Protected Access (WPA)/Exported image 20260724141418-6.png|Client COMMIT Phase AP Random a, A, q Random b, B,...]]
![[Attachments/Cybersecurity/Wi-Fi Protected Access (WPA)/Exported image 20260724141419-7.png|Client CONFIRM Phase AP Random a, A, q HashKCK, sA...]]

### OWE (Opportunistic Wireless Encryption)

The client and AP perform unauthenticated Diffie-Hellman during association and
derive an individual PMK, followed by normal key establishment.

- Intended to replace unencrypted open WLANs with per-client over-the-air
  encryption
- Provides no authentication of the AP or user and is vulnerable to an active
  person-in-the-middle impersonating the network

## WPA2 and WPA3 Threats

### KRACK (Key Reinstallation Attack)

Primarily an implementation attack against retransmission handling in the
four-way or related key handshakes. A vulnerable peer reinstalls an already
installed key—commonly after a retransmitted message 3—and can reset nonces or
replay state. Patched implementations must not reset state on reinstallation;
the attack is not simply “receiving multiple GTKs.”

### Dragonblood

- Transition-mode and negotiation behavior can expose downgrade or
  compatibility risks when WPA2 remains available
- Early SAE implementations and groups had timing/cache side channels and
  protocol weaknesses that enabled password attacks
- Current patched implementations, approved groups, hash-to-element SAE, strong
  passwords, and disabling unnecessary transition mode reduce these risks

## Related Notes

- [[Cybersecurity/Wireless Security/Wired Equivalent Privacy (WEP)|Wired Equivalent Privacy (WEP)]]
- [[Networking/Wireless/Wireless Networking|Wireless networking]]
- [[Cybersecurity/Identity and Access/IEEE 802.1X Port-Based Network Access Control.md|IEEE 802.1X Port-Based Network Access Control]]
- [[Cybersecurity/Cryptography/Diffie-Hellman Key Exchange|Diffie-Hellman Key Exchange]]

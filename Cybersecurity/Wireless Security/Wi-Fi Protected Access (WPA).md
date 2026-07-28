---
type: concept
domain: cybersecurity
status: imported
aliases:
  - Wi-Fi Protected Access
  - WPA
---

# Wi-Fi Protected Access (WPA)

To be WPA-Certified / Equipment must be tested in authorized testing labs.

- **Personal Mode:** Pre-shared key (PSK: configured in ASCII(min 8 char) or HEX(64 char)/group key used for authentication, ie. enter password in home Wi-Fi network and are authenticated / Common in small networks
- **Enterprise Mode:** 802.1x is used with an authentication server (RADIUS server)

![[Attachments/Cybersecurity/Wi-Fi Protected Access (WPA)/Exported image 20260724141405-0.png|Encryption Authentication WPAPersonal TKIP PSK WPA...]]

**MIC (Message Integriy Code):** Added to protect integrity of messages, includes sender MAC address, timestamp.

![[Attachments/Cybersecurity/Wi-Fi Protected Access (WPA)/Exported image 20260724141406-1.png|GMK 128 bits GMK 128 bits GTK 256 bits GTK 128 bit...]]

## GTK (Group Temporal Key)

Group key shared with all authenticated clients of AP.

- Handles Broacast, Multicast Traffic
- Derived from GMK (Group Master Key)
- Broadcast traffic: Client encrypts with PTK to AP, AP re-encrypts with GTK and broadcasts at lowest data rate (no ACKs for broadcast frames)

## WPA

### TKIP (Temporal Key Integrity Protocol)

Temporary solution for WEP.
**Confidentiality (Encryption):** Key Mixing algorithm create unique WEP key for every frame.
**Integrity:** MIC

![[Attachments/Cybersecurity/Wi-Fi Protected Access (WPA)/Exported image 20260724141408-2.png|WPA Personal TKIP Keys and keys everywhere PSK Pas...]]

### Four-Way Handshake

Happens everytime a client reconnects to WLAN.

1. Both Client and AP derive PMK from the PSK (PBKDF(PSK, SSID)).
2. AP sends Anonce to client.
3. Client derive PTK (PMK + Anonce + Snonce + ClientMac + APMac), Client sends snonce and MIC (PTK) to AP.
4. AP calcs the same PTK as client, AP send GTK and MIC(GTK) to client.
5. Client sends ACK of key installation.

![[Attachments/Cybersecurity/Wi-Fi Protected Access (WPA)/Exported image 20260724141409-3.png|TEK 4way Handshake TMK Hash Encryption Key Per Fra...]]
![[Attachments/Cybersecurity/Wi-Fi Protected Access (WPA)/Exported image 20260724141412-4.png|WEP IV extended to 48bit IV Reuse 100 years for re...]]

## WPA2

### CCMP (Counter Mode with Cipher Block Chaining Message Authentication Protocol)

Used in WPA2.

- AEAD (Authenticated Encryption with Associated Data): Encryption and Authentication combined
- AES used for both Encryption and Integrity (CBC and CTR mode)

**Confidentiality (Encryption):** AES (Advanced Encryption Standard) counter mode encryption: Most secure encryption protocol currently available, CTR mode.

![[Attachments/Cybersecurity/Wi-Fi Protected Access (WPA)/Exported image 20260724141417-5.png|Nonce Counter C1 Increment counter Key AES Encrypt...]]

**Integrity:** CBC-MAC (Cipher Block Chaining Message Authentication Code) used as MIC.

- Plaintext block with additional data to AES CBC mode, Last step produces MAC ensuring authentication and integrity

## WPA3

- GCMP / Can also use CCMP
- 802.1x authentication or SAE (Replaces PSK)
- PMF (Protected Management Frames): Protect 802.11 management frames eavesdrop/forge/spoof
  - SA Query Timeout: used in PMF to verify client's security association
- Forward Secrecy: Each session uses unique encryption key

### GCMP (Galosis / Counter Mode Protocol)

More secure and efficient than CCMP / Used in WPA3.

- Higher Data Throughput

**Confidentiality (Encryption):** AES
**Integrity:** GMAC (Galois Message Authentication Code) used as a MIC

### SAE (Simultaenous Authentication of Equals)

IEEE DragonFly key exchange / Based on DH key exchange involving PSK in deriving crypto keys.
Personal mode authentication, Protect four-way handshake when using.

![[Attachments/Cybersecurity/Wi-Fi Protected Access (WPA)/Exported image 20260724141418-6.png|Client COMMIT Phase AP Random a, A, q Random b, B,...]]
![[Attachments/Cybersecurity/Wi-Fi Protected Access (WPA)/Exported image 20260724141419-7.png|Client CONFIRM Phase AP Random a, A, q HashKCK, sA...]]

### OWE (Opportunistic Wireless Encryption)

Client and AP performs Diffie-Hellman, agree on shared secret, uses shared secret to encrypt the traffic.

- Open WLAN (cafe, airport, hotel) have zero encryption
- Happens at Wi-Fi Association
- Confidentiality, no authentication (meant for open WLANs)

## WPA2 and WPA3 Threats

### KRACK (Key Reinstallation Attack)

WPA1/2 Threat.

- Exploits 3rd part of the authentication handshake
- If client receives multiple GTK, reinstalls same key multiple times resetting associated nonce and replays counter back to their starting values (Counter / Keystream reuse)

### Dragonblood

WPA3 Threat.

- Downgrade attacks: WPA3 has transition mode to WPA2, attacker can force
- Side-channel attacks: SAE elliptic curve point password leaked information through timing and cache side channels. Measuring how long such operations took, attacker can recover information about the password and run offline dictionary attack

## Related Notes

- [[Cybersecurity/Wireless Security/Wired Equivalent Privacy (WEP)|Wired Equivalent Privacy (WEP)]]
- [[Networking/Wireless/Wireless Networking|Wireless networking]]
- [[Cybersecurity/Identity and Access/IEEE 802.1X Port-Based Network Access Control.md|IEEE 802.1X Port-Based Network Access Control]]
- [[Cybersecurity/Cryptography/Diffie-Hellman Key Exchange|Diffie-Hellman Key Exchange]]

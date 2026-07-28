---
type: concept
domain: cybersecurity
status: imported
aliases:
  - WEP
  - WEP (Wired Equivalent Privacy)
---

# Wired Equivalent Privacy (WEP)

Provide both authentication and encryption (RC4 Algorithm).

![[Attachments/Cybersecurity/Wired Equivalent Privacy (WEP)/Exported image 20260724141422-0.png|Challenge phrase 1. AP sends challenge phrase 2. C...]]

## Encryption and Shared-Key Protocol

- Sender, receiver has same key, symmetric key crypto
- Not possible for authentication alone
- Set a password on AP, enter on all devices
- WEP keys are 40 or 104 bits in length / not secure

![[Attachments/Cybersecurity/Wired Equivalent Privacy (WEP)/Exported image 20260724141423-1.png|WEP Encryption 1 IV KeyID WEP Shared Key 40 or 104...]]
![[Attachments/Cybersecurity/Wired Equivalent Privacy (WEP)/Exported image 20260724141425-2.png|Encrypted IV KeyID Data ICV Payload]]

- Sender calculates Integrity Check Value over data / uses CRC-32
- Each side has 104 bit shared key, Sender creates 24 bit IV, appends to key making 128bit key
- Sender also appends KeyID (8bit)
- Data in frame + ICV encrypted with RC4, keystream are XORed with bytes of data & ICV
- IV & KeyID appended to encrypted data

![[Attachments/Cybersecurity/Wired Equivalent Privacy (WEP)/Exported image 20260724141426-3.png|WEP Decryption 1 IV KeyID WEP Shared Key 40 or 104...]]
![[Attachments/Cybersecurity/Wired Equivalent Privacy (WEP)/Exported image 20260724141431-4.png|Encrypted IV KeyID Data ICV Payload]]

- Receiver extracts IV in plaintext
- Inputs IV, shared secret key into pesudo-random generator and get key stream
- XORs keystream with encryted data to decrypt data + ICV
- Verifies integrity with ICV

## Vulnerabilities

- CRC-32 used as Integrity Check Vector: Fine for random errors but not malicious one
  - Linear, possible to compute difference of two CRCs
  - Flipping bit n = CRC deterministic bits flipped
- 24 bit IV: IVs eventually reused
  - IV reuse produces same keystream

![[Attachments/Cybersecurity/Wired Equivalent Privacy (WEP)/Exported image 20260724141432-5.png|Easy to recover plaintext if IV is reused C1C2P10P...]]

## WEP Authentication

**Nonce:** Number used only once in a life time / Done before association.

- Not all APs do it

![[Attachments/Cybersecurity/Wired Equivalent Privacy (WEP)/Exported image 20260724141435-6.png|Authenticated Request Nonce R 128 bytes Nonce encr...]]

## CKIP (Cisco Key Integrity Protocol)

Access Points and WLC manage session keys using CKIP / rotating and adding MIC to ensure integrity.

- Layer 2 Security Mechanism

**Confidentiality (Encryption):** Rotating WEP key
**Integirty:** MIC

## Related Notes

- [[Cybersecurity/Wireless Security/Wi-Fi Protected Access (WPA)|Wi-Fi Protected Access (WPA)]]
- [[Networking/Wireless/Wireless Networking|Wireless networking]]

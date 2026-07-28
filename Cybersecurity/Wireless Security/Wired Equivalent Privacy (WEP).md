---
type: concept
domain: cybersecurity
status: reviewed
aliases:
  - WEP
  - WEP (Wired Equivalent Privacy)
---

# Wired Equivalent Privacy (WEP)

WEP is an obsolete IEEE 802.11 confidentiality mechanism based on RC4. It has
practical key-recovery, forgery, and replay weaknesses and must not be used for
security.

![[Attachments/Cybersecurity/Wired Equivalent Privacy (WEP)/Exported image 20260724141422-0.png|Challenge phrase 1. AP sends challenge phrase 2. C...]]

## Encryption and Shared-Key Protocol

- Sender and receiver share one of up to four configured secret keys
- The secret portion is commonly 40 or 104 bits; a 24-bit IV creates nominal
  64- or 128-bit RC4 keying input
- A passphrase UI is vendor-specific and does not imply a standard
  password-based derivation
- Open-system authentication authenticates no client identity; WEP shared-key
  authentication is also insecure

![[Attachments/Cybersecurity/Wired Equivalent Privacy (WEP)/Exported image 20260724141423-1.png|WEP Encryption 1 IV KeyID WEP Shared Key 40 or 104...]]
![[Attachments/Cybersecurity/Wired Equivalent Privacy (WEP)/Exported image 20260724141425-2.png|Encrypted IV KeyID Data ICV Payload]]

- Sender calculates Integrity Check Value over data / uses CRC-32
- The sender combines a 24-bit IV with the selected 40- or 104-bit shared key
  as RC4 keying material
- The transmitted IV/KeyID field is four octets: a 24-bit IV plus control bits,
  including a 2-bit Key ID
- Data in frame + ICV encrypted with RC4, keystream are XORed with bytes of data & ICV
- IV & KeyID appended to encrypted data

![[Attachments/Cybersecurity/Wired Equivalent Privacy (WEP)/Exported image 20260724141426-3.png|WEP Decryption 1 IV KeyID WEP Shared Key 40 or 104...]]
![[Attachments/Cybersecurity/Wired Equivalent Privacy (WEP)/Exported image 20260724141431-4.png|Encrypted IV KeyID Data ICV Payload]]

- Receiver extracts IV in plaintext
- Inputs the IV and shared secret key into RC4 to reproduce the keystream
- XORs the keystream with encrypted data to recover data and ICV
- Verifies integrity with ICV

## Vulnerabilities

- CRC-32 used as Integrity Check Vector: Fine for random errors but not malicious one
  - Linear, possible to compute difference of two CRCs
  - Flipping bit n = CRC deterministic bits flipped
- 24 bit IV: IVs eventually reused
  - IV reuse produces same keystream

![[Attachments/Cybersecurity/Wired Equivalent Privacy (WEP)/Exported image 20260724141432-5.png|Easy to recover plaintext if IV is reused C1C2P10P...]]

## WEP Authentication

WEP supports open-system and optional shared-key authentication before
association. Shared-key authentication sends a plaintext challenge and its
RC4-encrypted form, exposing keystream material and making security worse.

![[Attachments/Cybersecurity/Wired Equivalent Privacy (WEP)/Exported image 20260724141435-6.png|Authenticated Request Nonce R 128 bytes Nonce encr...]]

## CKIP (Cisco Key Integrity Protocol)

CKIP was a proprietary Cisco mitigation for legacy WEP deployments that added
key permutation/rotation and integrity features. It is obsolete and is not a
substitute for WPA2 or WPA3.

- Layer 2 Security Mechanism

**Confidentiality (Encryption):** Rotating WEP key
**Integrity:** MIC

## Related Notes

- [[Cybersecurity/Wireless Security/Wi-Fi Protected Access (WPA)|Wi-Fi Protected Access (WPA)]]
- [[Networking/Wireless/Wireless Networking|Wireless networking]]

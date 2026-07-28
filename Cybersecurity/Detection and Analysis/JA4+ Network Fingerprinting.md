---
type: concept
domain: cybersecurity
status: imported
aliases:
  - JA4+
---

# JA4+ Network Fingerprinting

Modern suite of methods for behavior fingerprinting protocols

- Modular and more human readable
 
## JA4

TLS Client Fingerprint

![[Attachments/Cybersecurity/JA4+ Network Fingerprinting/Exported image 20260724141004-0.png|Protocol, TCP t QUIC q TLS version, 1.2 12, 1.3 13...]]

## JA4Server

TLS Server Fingerprint

![[Attachments/Cybersecurity/JA4+ Network Fingerprinting/Exported image 20260724141006-1.png|JA4S TLS Server Response Fingerprint Protocol, TCP...]]

## JA4H

HTTP Client Fingerprint

![[Attachments/Cybersecurity/JA4+ Network Fingerprinting/Exported image 20260724141007-2.png|FOXIO JA4H HTTP Client Fingerprint HTTP Method, GE...]]

## a, b: Application Fingerprint

c: Website Cookie fingerprint  
d: User Cookie fingerprint
 
## JA4L

Light Distance/Location Fingerprint

![[Attachments/Cybersecurity/JA4+ Network Fingerprinting/Exported image 20260724141009-3.png|x10 JA4L Light DistanceLocation Fingerprint Oneway...]]

- Passively estimates Distance between client and server
 
## JA4X

### X.509 Fingerprint

- Fingerprints how certificate is created not the certificate itself
- Attackers change content of their certs not the structure or the tool used to generate

![[Attachments/Cybersecurity/JA4+ Network Fingerprinting/Exported image 20260724141011-4.png|JA4X X509 Fingerprint fingerprints how a cert is c...]]

## JA4SSH

Fingerprints SSH Sessions

- Does not fingerprint SSH Client / Server

![[Attachments/Cybersecurity/JA4+ Network Fingerprinting/Exported image 20260724141013-5.png|FOXIO JA4SSH SSH Traffic Fingerprint fingerprints ...]]

## JA4T

TCP OS/Device Fingerprinting

![[Attachments/Cybersecurity/JA4+ Network Fingerprinting/Exported image 20260724141017-6.png|oxIO JA4TS TCP Fingerprint . TCP Window Size . TCP...]]

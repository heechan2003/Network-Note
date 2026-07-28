---
type: concept
domain: cybersecurity
status: reviewed
aliases:
  - JA4+
sources:
  - https://github.com/FoxIO-LLC/ja4
---

# JA4+ Network Fingerprinting

JA4+ is FoxIO's suite of network fingerprinting methods. A fingerprint
summarizes observable protocol behavior; it is evidence for grouping and
hunting, not proof of a particular user, program, device, or malicious intent.

- The methods use modular, partially human-readable fields
- Intermediaries, protocol libraries, configuration, network conditions, and
  deliberate mimicry can change or collide fingerprints
- JA4 is BSD-3-Clause, while the other JA4+ methods use the separate FoxIO
  license; check that license before redistribution or commercial use
 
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

- Estimates latency or a light-distance proxy from observed timing. Queueing,
  routing asymmetry, capture position, and host behavior make this an
  approximation, not a physical-location measurement.
 
## JA4X

### X.509 Fingerprint

- Summarizes structural elements of an X.509 certificate rather than hashing
  every certificate byte
- Similar structures can suggest a common generation process, but attribution
  requires corroborating evidence

![[Attachments/Cybersecurity/JA4+ Network Fingerprinting/Exported image 20260724141011-4.png|JA4X X509 Fingerprint fingerprints how a cert is c...]]

## JA4SSH

Fingerprints SSH Sessions

- Does not fingerprint SSH Client / Server

![[Attachments/Cybersecurity/JA4+ Network Fingerprinting/Exported image 20260724141013-5.png|FOXIO JA4SSH SSH Traffic Fingerprint fingerprints ...]]

## JA4T

TCP OS/Device Fingerprinting

![[Attachments/Cybersecurity/JA4+ Network Fingerprinting/Exported image 20260724141017-6.png|oxIO JA4TS TCP Fingerprint . TCP Window Size . TCP...]]

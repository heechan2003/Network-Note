---
type: concept
domain: cybersecurity
status: imported
---

# Cybersecurity Fundamentals

## CIA Triad

### Confidentiality

Information is not disclosed to unauthorized entities or processes.

### Integrity

Information and systems are protected against unauthorized modification or
destruction. Integrity does not by itself prove who created the data.

### Availability

Authorized users can access information and services when needed.
 
### Non-Repudiation

Evidence can help demonstrate that a claimed action or event occurred and who
was responsible. Cryptographic signatures can contribute to non-repudiation,
but the conclusion also depends on key custody, identity proofing, logs, policy,
and legal context.
 
### Vulnerability

A weakness in a system, procedure, implementation, or control that a threat
source could exploit.
 
### Exploit

Code, data, commands, or a technique that takes advantage of a vulnerability.
An exploit can be used by an attacker or by an authorized tester.
 
### Threat

Any circumstance or event with the potential to adversely affect operations,
assets, people, or the environment. A threat source can be malicious,
accidental, structural, or environmental; it is not limited to a human actor.

Risk depends on both likelihood and impact. A vulnerability does not guarantee
exploitation, and a threat can cause harm without exploiting a software flaw.
 
### Mitigation Technique

A safeguard or countermeasure that reduces likelihood or impact. Controls can
be preventive, detective, corrective, deterrent, or compensating; they rarely
eliminate all risk.
 
## Bits Of Security

Security strength is an estimate of the work required for the best known attack
against a specified cryptographic property and threat model.

- `k` bits of security means roughly \(2^k\) operations for that attack, not
  necessarily decrypting a cipher
- Key size, block size, digest size, algorithm structure, quantum assumptions,
  and attack goal can produce different security strengths

---
type: concept
domain: cybersecurity
status: reviewed
aliases:
  - Password-Related Attacks
---

# Password Attacks

## Guessing

Manual or automated attempts based on knowledge of the target.

## Dictionary Attack

Tries candidate words, known passwords, and rule-based variations.

## Brute Force Attack

Systematically searches a candidate space. Online attempts are constrained by
rate limits and detection; an offline attack against stolen password verifiers
can be much faster and depends heavily on the password-hashing scheme and cost.

## Password Spraying and Credential Stuffing

- Password spraying tries a small number of common passwords across many
  accounts to avoid per-account lockouts
- Credential stuffing reuses username/password pairs exposed by another
  service

Defenses include unique passwords, password managers, breached-password
screening, slow salted password hashing, rate controls, monitoring, and
phishing-resistant MFA.

## Related Notes

- [[Cybersecurity/Identity and Access/Multi-Factor Authentication (MFA)|Multi-Factor Authentication (MFA)]]

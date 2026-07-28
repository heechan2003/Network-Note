---
type: concept
domain: cybersecurity
status: reviewed
aliases:
  - Multi-Factor Authentication
  - MFA
sources:
  - https://pages.nist.gov/800-63-4/sp800-63b.html
---

# Multi-Factor Authentication (MFA)

Multi-factor authentication requires evidence from at least two distinct
authentication-factor categories. Two passwords, or a password plus security
questions, are still one factor category.

MFA materially reduces account-takeover risk, but no universal blocking
percentage applies. Prefer phishing-resistant cryptographic authenticators such
as correctly configured WebAuthn/FIDO credentials where the risk warrants it;
SMS and one-time codes remain susceptible to phishing and other attacks.
 
## Something You Know

Password, PIN, or activation secret. A username identifies an account and is
not normally an authentication factor.
 
## Something You Have

A cryptographic authenticator, hardware token, smart card, or registered
device. Merely knowing a phone number is not possession.
 
## Something You Are

Biometric characteristics such as a fingerprint or face measurement. In NIST's
model, biometrics are used with a physical authenticator and are not secret;
systems need presentation-attack defenses and a non-biometric alternative.

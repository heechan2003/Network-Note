---
type: concept
domain: foundations
status: reviewed
aliases:
  - Trusted Platform Module
---

# Trusted Platform Module (TPM)

A Trusted Platform Module provides hardware-backed root-of-trust functions for a computer or device. It may be implemented as a discrete chip, integrated hardware, or firmware-backed TPM, and can protect keys and perform defined cryptographic operations in an isolated environment.
 
## Measured Boot and Secure Boot

During measured boot, firmware and software measurements are extended into the TPM's Platform Configuration Registers (PCRs). Secure Boot separately verifies authorized boot components before executing them; a TPM can record measurements but is not, by itself, the Secure Boot verifier.
 
## Disk Encryption Key Storage

A disk-encryption system can use a TPM to seal or protect key material so that it is released only when policy conditions, such as expected platform measurements, are satisfied. The implementation determines whether the TPM stores a key, wraps it, or protects another unlocking secret.
 
## Platform Integrity

Supports attestation by signing selected platform measurements so that a verifier can evaluate the device's reported state.

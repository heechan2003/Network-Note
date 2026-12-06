---
type: command
domain: networking
status: draft
aliases:
  - Enable (Cisco IOS)
---

# Passwords (Cisco IOS)
## Privileged EXEC
```text
> enable
(config)# enable password <password>
(config)# enable [algorithm-type {md5 | sha256 | scrypt}] secret <secret>
```
- `enable password`: legacy plaintext form / avoid for new configurations
- `enable secret`: hashed form / takes precedence when both exist
- No `algorithm-type`:
	- IOS XE 16.10.1+ stores type 9 (scrypt)
	- older releases: type 5 (MD5)

## Local Accounts
Console and VTY lines
```text
(config)# username <username> password <password>
(config)# username <username> [algorithm-type {md5 | sha256 | scrypt}] secret <secret>
```
- `password`: plaintext form / avoid for new configurations
- `secret`: hashed form

## Password Encryption
```text
(config)# service password-encryption
```
Global command that converts every plaintext (Type 0) password in the configuration to Type 7
- Leaves `secret` values unchanged because they are already hashed
- Type 7 is reversible obfuscation

## Password Types
| Type | Produced By                   | Storage                          | Strength                         |
| ---- | ----------------------------- | -------------------------------- | -------------------------------- |
| 0    | `password` forms              | Plaintext                        | None                             |
| 7    | `service password-encryption` | Reversible Cisco Vigenère cipher | Weak / decodable from the config |
| 5    | `algorithm-type md5`          | Salted MD5 hash                  | Weak                             |
| 8    | `algorithm-type sha256`       | PBKDF2 with SHA-256 hash         | Strong                           |
| 9    | `algorithm-type scrypt`       | scrypt hash                      | Strong / Cisco recommended       |
Use Type 8 or 9 for new configurations

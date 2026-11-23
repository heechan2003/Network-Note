---
type: command
domain: networking
status: reviewed
---

# Enable (Cisco IOS)
## Privileged Access
- `> enable`: enter privileged EXEC mode from user EXEC mode

## Password Protection
```text
(config)# service password-encryption
(config)# enable password <password>
(config)# enable [algorithm-type {md5 | sha256 | scrypt}] secret <secret>
(config)# username <username> [algorithm-type {md5 | sha256 | scrypt}] secret <secret>
```
- `service password-encryption`: apply reversible Type 7 obfuscation to supported plaintext passwords
- `enable password`: legacy fallback / avoid for new configurations
- `enable secret`: hashed privileged EXEC secret / takes precedence when both exist
- `algorithm-type`: choose the hash, stored as Type 5, 8, or 9

### Password Types
| Type | Storage                          | Strength                          |
| ---- | -------------------------------- | --------------------------------- |
| 0    | Plaintext                        | None                              |
| 7    | Reversible Cisco Vigenère cipher | Weak / decodable from the config  |
| 5    | Salted MD5 hash                  | Weak                              |
| 8    | PBKDF2 with SHA-256 hash         | Strong                            |
| 9    | scrypt hash                      | Strong / Cisco recommended        |
Use Type 8 or 9 for new configurations
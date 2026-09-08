---
type: command
domain: networking
status: reviewed
---

# Enable (Cisco IOS)
## Privileged Access
- `> enable`: enter privileged EXEC mode from user EXEC mode

## Password Protection
- `(config)# service password-encryption`: apply reversible Type 7 obfuscation to
  supported plaintext passwords
- `(config)# enable password <password>`: legacy fallback; avoid for new configurations
- `(config)# enable secret <secret>`: configure a hashed privileged-EXEC secret

Type 7 is not secure encryption and does not protect a configuration from
someone who can read it.

The stored hash type depends on the command form, IOS/IOS XE release, and
platform. Older releases used weak Type 5 MD5 hashes; supported modern releases
offer stronger Type 8/9 forms. If both commands exist, `enable secret` takes
precedence.

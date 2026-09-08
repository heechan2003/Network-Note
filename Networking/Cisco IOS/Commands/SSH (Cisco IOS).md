---
type: command
domain: networking
status: reviewed
---

# SSH (Cisco IOS)
## Session Logging
```text
# terminal monitor
```

This displays monitor-level logging messages on the current VTY session.

## Server Setup
```text
(config)# hostname <device-name>
(config)# ip domain name <domain-name>
(config)# crypto key generate rsa
(config)# ip ssh version 2
```

Traditional IOS RSA key generation requires a hostname and domain name.
Supported key types, key sizes, and SSH algorithms vary by platform and
release; disable obsolete algorithms when the platform permits.

## Line Access
```text
(config)# line console 0
(config)# line vty <first-line> <last-line>
```

These commands enter console- or virtual-terminal-line configuration mode.

```text
(config-line)# password <line-password>
(config-line)# login
(config-line)# login local
```

`login` uses the configured line password. `login local` authenticates against
the local username database. Prefer individual accounts and protected secrets.

```text
(config-line)# exec-timeout <minutes> <seconds>
(config-line)# transport input {ssh | telnet | all | none}
(config-line)# access-class <acl-name-or-number> in
```

`exec-timeout` logs out an idle session on that line. Permit SSH and exclude
Telnet unless cleartext remote access is an explicit lab requirement. An
inbound `access-class` restricts source addresses that may open a session.
 ![[Attachments/Networking/SSH (Cisco IOS)/Exported image 20260724103207-0.png|SW1 configenable secret ccna SW1 configusername je...]]

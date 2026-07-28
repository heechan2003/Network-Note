---
type: command
domain: networking
status: reviewed
---

# SSH (Cisco IOS)

```text
terminal monitor
```

This displays monitor-level logging messages on the current VTY session.

```text
! Global configuration mode
hostname device-name
ip domain name example.invalid
crypto key generate rsa
ip ssh version 2
```

Traditional IOS RSA key generation requires a hostname and domain name.
Supported key types, key sizes, and SSH algorithms vary by platform and
release; disable obsolete algorithms when the platform permits.

```text
line console 0
line vty first-line last-line
```

These commands enter console- or virtual-terminal-line configuration mode.

```text
password line-password
login
login local
```

`login` uses the configured line password. `login local` authenticates against
the local username database. Prefer individual accounts and protected secrets.

```text
exec-timeout minutes seconds
transport input {ssh | telnet | all | none}
access-class access-list-number-or-name in
```

`exec-timeout` logs out an idle session on that line. Permit SSH and exclude
Telnet unless cleartext remote access is an explicit lab requirement. An
inbound `access-class` restricts source addresses that may open a session.
 ![[Attachments/Networking/SSH (Cisco IOS)/Exported image 20260724103207-0.png|SW1 configenable secret ccna SW1 configusername je...]]

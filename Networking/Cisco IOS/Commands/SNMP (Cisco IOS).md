---
type: command
domain: networking
status: reviewed
---

# SNMP (Cisco IOS)

```text
! Global configuration mode
snmp-server community community-string {ro | rw} [access-list]
```

`ro` permits read operations; `rw` can also permit SET operations. Community
strings are cleartext-equivalent shared secrets, so restrict them with an ACL
and prefer SNMPv3 authentication and privacy where supported.

```text
snmp-server host manager-address version 2c community-string
```

SNMPv3 host syntax uses a configured SNMPv3 username and security level rather
than an SNMPv2c community string.

```text
snmp-server enable traps [notification-type]
```

Available notification types, such as link-state or configuration
notifications, vary by platform and release. Configure only the required
notifications and verify the destination and source interface.

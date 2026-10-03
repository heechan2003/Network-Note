---
type: command
domain: networking
status: reviewed
concepts:
  - "[[Networking/Application/Simple Network Management Protocol (SNMP)|SNMP]]"
---

# SNMP (Cisco IOS)

## Verification
```text
# show snmp
# show snmp group
# show snmp user
# show snmp host
```

## Community Access
```text
(config)# snmp-server community <community-string> {ro | rw} [<access-list>]
```
`ro` permits read operations
`rw` can also permit SET operations

## Notification Hosts
```text
(config)# snmp-server host <manager-address> version 2c <community-string>
```

## Notifications
```text
(config)# snmp-server enable traps [<notification-type>]
```

## SNMPv3
```text
(config)# snmp-server group <group-name> v3 {noauth | auth | priv} [read <view>] [write <view>]
(config)# snmp-server user <username> <group-name> v3 auth {md5 | sha} <auth-password> priv {des | aes 128 | aes 256} <priv-password>
(config)# snmp-server host <manager-address> version 3 {noauth | auth | priv} <username>
```
`noauth`: no authentication, no encryption
`auth`: authentication only, no encryption
`priv`: authentication and encryption (most secure)
- security level configured on the group must match or exceed the level used by its members' `snmp-server user` and the `snmp-server host` notification

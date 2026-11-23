---
type: command
domain: networking
status: reviewed
concepts:
  - "[[Networking/Operations/Simple Network Management Protocol (SNMP)|SNMP]]"
sources:
  - "https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/snmp/configuration/xe-17-x/snmp-xe-17-book/nm-snmp-cfg-snmp-support.html"
  - "https://www.cisco.com/c/en/us/support/docs/field-notices/725/fn72509.html"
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
Only command required for SNMPv2c polling (first `snmp-server` command entered enables the agent)
- `ro` permits read operations
- `rw` can also permit SET operations


## System Information
```text
(config)# snmp-server location <location-text>
(config)# snmp-server contact <contact-text>
```
set the sysLocation and sysContact MIB objects (Optional)

## Notification Hosts
```text
(config)# snmp-server host <manager-address> version 2c <community-string>
```

## Notifications
```text
(config)# snmp-server enable traps [<notification-type>]
```
Host and trap configuration apply only to notifications the device sends
- polling does not need them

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
- IOS XE 17.11.1a and later reject `md5` and `des` (and 3DES) for SNMPv3 users by default

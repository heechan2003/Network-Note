---
type: command
domain: networking
status: draft
sources:
  - https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/prog/configuration/1612/b_1612_programmability_cg/configuring_yang_datamodel.html
  - https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/prog/configuration/1612/b_1612_programmability_cg/restconf_programmable_interface.html
  - https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/prog/configuration/1612/b_1612_programmability_cg/netconf_and_restconf_service_level_acls.html
concepts:
  - "[[Automation/Network Programmability/NETCONF and RESTCONF|NETCONF and RESTCONF]]"
---

# NETCONF and RESTCONF (Cisco IOS)

## Verification
`# show netconf-yang datastores`: datastore status
`# show netconf-yang sessions [detail]`: active NETCONF sessions
`# show netconf-yang statistics`
`# show platform software yang-management process`: health of the model-driven programmability processes
- `confd` for both / `ncsshd` for NETCONF / `nginx` for RESTCONF

## Prerequisites
```text
(config)# aaa new-model
(config)# aaa authentication login default local
(config)# aaa authorization exec default local
(config)# username <username> privilege 15 password <password>
```
NETCONF and RESTCONF users require privilege level 15

## NETCONF
```text
(config)# netconf-yang
```
Enables NETCONF / uses SSH port 830 by default

### Candidate Datastore
```text
(config)# netconf-yang feature candidate-datastore
```
Candidate datastore is shared by all NETCONF sessions
- lock it before editing to prevent conflicting commits

## RESTCONF
```text
(config)# restconf
(config)# ip http secure-server
```
Enables RESTCONF over HTTPS / uses the same privilege 15 user as NETCONF

## Service-Level ACLs
```text
(config)# netconf-yang ssh {ipv4 | ipv6} access-list name <acl-name>
(config)# restconf {ipv4 | ipv6} access-list name <acl-name>
```
Limits which hosts can open NETCONF or RESTCONF sessions on any interface
- Named standard or extended ACL only


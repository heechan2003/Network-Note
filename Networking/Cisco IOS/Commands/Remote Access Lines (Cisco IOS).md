---
type: command
domain: networking
status: reviewed
aliases:
  - SSH (Cisco IOS)
sources:
  - https://www.cisco.com/c/en/us/support/docs/ios-nx-os-software/ios-xe-17/221107-filter-traffic-destined-to-cisco-ios-xe.html
  - https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/https/command/nm-https-cr-book.pdf
---

# Remote Access Lines (Cisco IOS)
## Verification
```text
# show ip ssh
# show ssh
```
`show ip ssh`: SSH server state, version, authentication timeout, and retries
`show ssh`: active SSH sessions with version, encryption, state, and username

## Session Logging
```text
# terminal monitor
```
Displays monitor-level logging messages on the current VTY session
- log/debug messages go to console by default

## Server Setup
```text
(config)# hostname <device-name>
(config)# ip domain name <domain-name>
(config)# crypto key generate rsa
(config)# ip ssh version 2
```
Traditional IOS RSA key generation requires a hostname and domain name
`ip ssh version 2`: accepts only SSHv2
- without it the server accepts both SSHv1 and SSHv2 (compatibility mode, `show ip ssh` reports 1.99) / SSHv1 is weaker and was never standardized

## Line Access
```text
(config)# line console 0
(config)# line aux 0
(config)# line vty <first-line> <last-line>
```
`console 0`: console-line configuration mode
`aux 0`: auxiliary line for dial-up modem access
`vty`: virtual-terminal-line configuration mode

```text
(config-line)# password <line-password>
(config-line)# login
(config-line)# login local
```
`login` uses the configured line password (VTY lines enabled default)
- setting only `password`: prompts password without username / session refused without password
`login local` authenticates against the local username database

```text
(config-line)# exec-timeout <minutes> <seconds>
(config-line)# absolute-timeout <minutes>
(config-line)# logout-warning <seconds>
(config-line)# transport input {ssh | telnet | all | none}
(config-line)# access-class <acl-name-or-number> in
```
`exec-timeout` logs out an idle session on that line (default 10 min)
`absolute-timeout` ends the session after the set time even if it is in use
- `logout-warning` warns the user before forced logout
`transport input` permits only the listed protocols / session using any other protocol is refused
inbound `access-class` restricts source addresses that may open a session.
 ![[Attachments/Networking/Remote Access Lines (Cisco IOS)/Exported image 20260724103207-0.png|SW1 configenable secret ccna SW1 configusername je...]]

## HTTP Server Access
```text
(config)# ip http access-class ipv4 {<acl-number> | <acl-name>}
```
Same idea as VTY `access-class` for the HTTP/HTTPS server
- Standard ACL only / covers `ip http secure-server` too

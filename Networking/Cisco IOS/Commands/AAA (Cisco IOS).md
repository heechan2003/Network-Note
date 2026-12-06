---
type: command
domain: networking
status: draft
aliases:
  - AAA commands
  - TACACS+ (Cisco IOS)
  - RADIUS (Cisco IOS)
concepts:
  - "[[Cybersecurity/Identity and Access/Authentication Servers#AAA Server|AAA servers]]"
---

# AAA (Cisco IOS)
Cisco IOS commands for AAA with AAA servers such as RADIUS and TACACS+.

## Verification
```text
# show aaa servers
# show aaa method-lists {authentication | authorization | accounting}
# show aaa sessions
# test aaa group {radius | tacacs+ | <group-name>} <username> <password> {legacy | new-code}
# debug aaa authentication
# debug aaa authorization
```

## Activation
```text
(config)# aaa new-model
```
`aaa new-model`: the method list named `default` authenticates every line at once
- One wrong default list can deny access to device on all lines including console

## Server Definitions
### RADIUS
```text
(config)# radius server <server-name>
(config-radius-server)# address ipv4 <ip-address> [auth-port <port-number>] [acct-port <port-number>]
(config-radius-server)# key <shared-secret>
```

### TACACS+
```text
(config)# tacacs server <server-name>
(config-server-tacacs)# address ipv4 <ip-address>
(config-server-tacacs)# key <shared-secret>
```

### Server Groups
```text
(config)# aaa group server {radius | tacacs+} <group-name>
(config-sg-radius)# server name <server-name>
```
group lets a method list reference a specific set of servers instead of every server of that type

## Method Lists
Ordered set of sources IOS asks for authentication, authorization, accounting decision
- Methods are tried in the order listed, and the next method is used only when the current one fails to respond
- Explicit reject from reachable server ends the attempt rather than falling through
- `default` list applies to every line that has no named list applied

| Method               | Checks                                               | Used By                       |
| -------------------- | ---------------------------------------------------- | ----------------------------- |
| `group <group-name>` | Only the servers in that AAA server group            | All                           |
| `group radius`       | Every defined RADIUS server                          | All                           |
| `group tacacs+`      | Every defined TACACS+ server                         | All                           |
| `local`              | Local username database, username not case sensitive | Authentication, authorization |
| `local-case`         | Local username database, username case sensitive     | Authentication                |
| `enable`             | The enable password                                  | Authentication                |
| `line`               | The password configured on the line itself           | Authentication                |
| `if-authenticated`   | Any user who has already authenticated               | Authorization                 |
| `none`               | Nothing, the request is granted                      | Authentication, authorization |

Accounting takes `none` as a record type (`start-stop`, `stop-only`, `none`), not as a fallback method

### Line Application
```text
(config)# line vty 0 15
(config-line)# login authentication {default | <list-name>}
(config-line)# authorization exec {default | <list-name>}
```
Named list takes effect only on the lines where it is applied

## Authentication
```text
(config)# aaa authentication login {default | <list-name>} <method> [<method>]...
(config)# aaa authentication enable default <method> [<method>]...
```

## Authorization
```text
(config)# aaa authorization exec {default | <list-name>} <method> [<method>]...
(config)# aaa authorization commands <privilege-level> {default | <list-name>} <method> [<method>]...
```
- `exec`: whether a user may open EXEC session and at what privilege level
- RADIUS: combines them and cannot authorize individual commands
- TACACS+: Per-command authorization / separates authentication from authorization

### Local Privilege Levels
Privilege levels authorize commands without a TACACS+ server
- `aaa authorization exec` assigns when a server is used
```text
(config)# username <username> privilege <privilege-level> secret <password>
(config)# privilege exec level <privilege-level> <command>
(config)# enable secret level <privilege-level> <password>
> show privilege
```
- 16 levels: 0 holds a few commands such as `enable`, 1 is user EXEC, 15 is privileged EXEC

## Accounting
```text
(config)# aaa accounting exec {default | <list-name>} {start-stop | stop-only | none} <method>
(config)# aaa accounting commands <privilege-level> {default | <list-name>} {start-stop | stop-only | none} <method>
```

## Local Fallback
```text
(config)# username <username> privilege <privilege-level> secret <password>
(config)# enable secret <password>
```
Local credentials back up server-based methods when the AAA servers are unreachable


---
type: command
domain: networking
status: draft
sources:
  - https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/eem/configuration/xe-16/eem-xe-16-book/eem-policy-cli.html
  - https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/eem/command/eem-cr-book.pdf
concepts:
  - "[[Automation/Network Programmability/Embedded Event Manager (EEM)|EEM]]"
---

# EEM (Cisco IOS)

## Verification
```text
# show event manager policy registered
# show event manager history events
# debug event manager action cli
# debug event manager action mail
# debug event manager all
```
`debug`:
- `cli`: shows each CLI action as the applet runs
- `mail`: shows SMTP activity and errors

## Applets
`(config)# event manager applet <applet-name>`: creates the applet
- one `event` and multiple `action` lines
`(config)# event manager session cli username <username>`: required for CLI actions when AAA command authorization is enabled
`# event manager run <applet-name>`: runs an applet registered with `event none`

**Manual Applet Calling a Tcl Script**
```text
(config)# event manager applet PING_TEST
(config-applet)# event none
(config-applet)# action 1.0 cli command "enable"
(config-applet)# action 2.0 cli command "tclsh flash:/ping.tcl"
# event manager run PING_TEST
```

## Events
```text
(config-applet)# event syslog pattern "<regex>" [occurs <count>] [period <seconds>]
(config-applet)# event cli pattern "<regex>" sync {yes | no} [skip {yes | no}]
(config-applet)# event timer watchdog time <seconds>
(config-applet)# event timer countdown time <seconds>
(config-applet)# event timer cron cron-entry "<cron-entry>"
(config-applet)# event track <object-number> state {up | down | any}
(config-applet)# event none
```
`<cron-entry>` uses the format minute, hour, day of month, month, day of week
`event cli`:
- `sync no`: `skip` required
- `sync yes`: no `skip` / `_exit_status` decides

## Actions
```text
(config-applet)# action <label> cli command "<command>" [pattern "<regex>"]
(config-applet)# action <label> syslog [priority <level>] msg "<message>"
(config-applet)# action <label> mail server <server> to <recipient> from <sender> subject "<subject>" body "<body>"
(config-applet)# action <label> puts "<text>"
(config-applet)# action <label> set <variable-name> <value>
```
`mail`:
- `<server>`: IP address or hostname of SMTP server the router can reach
- `<recipient>`: To address
- `<sender>` : From address

`pattern`: ends the action when the output matches `<regex>`, not the router prompt / the next `cli command` sends the reply
- Needed only for commands that ask a question, such as `[confirm]`
- A pattern that never matches leaves the action waiting until the applet's maxrun timer ends it

## Logic
```text
(config-applet)# action <label> regexp "<pattern>" "<input>" [<match-var> [<submatch-var> ...]]
(config-applet)# action <label> if <value> {eq | ne | lt | le | gt | ge} <value>
(config-applet)# action <label> else
(config-applet)# action <label> foreach <iterator-var> "<input>" ["<delimiter>"]
(config-applet)# action <label> break
(config-applet)# action <label> end
(config-applet)# action <label> increment <variable-name> [<value>]
(config-applet)# action <label> add {<integer> | <variable-name>} {<integer> | <variable-name>}
(config-applet)# action <label> append <variable-name> <value>
```
- `regexp`: the first variable gets the whole match / each parenthesized group fills the next variable, e.g. `"Nbr ([0-9.]+)" "$_syslog_msg" match nbr` puts the bare neighbor ID in `$nbr`
- `foreach`: a `"\n"` delimiter iterates line by line
- `end` closes each `if` and `foreach` / `break` leaves a loop early and closes nothing
- `increment` adds 1 by default / `add` leaves both operands unchanged and stores the sum in `$_result`

## Variables
```text
(config)# event manager environment <variable-name> <value>
```
Referenced in actions as `$<variable-name>`
- Cisco-defined variables begin with an underscore

| Built-in Variable | Holds                                                           |
| ----------------- | --------------------------------------------------------------- |
| `_cli_result`     | Output of the last `cli command`, ending with the router prompt |
| `_syslog_msg`     | Syslog message that triggered the applet                        |
| `_regexp_result`  | `1` if the last `regexp` matched / `0` if not                   |
| `_result`         | Answer of the last `add`, `subtract`, `multiply`, or `divide`   |
| `_exit_status`    | Whether a `sync yes` CLI applet lets the typed command run      |

|Email Variable|Holds|
|---|---|
|`_email_server`|SMTP server address or name|
|`_email_to`|Recipient address|
|`_email_from`|Sender address|
|`_email_cc`|Additional recipient addresses|

## Use Cases
**Configuration: Interface Recovery**
Re-enable an interface when someone shuts it down
```text
(config)# event manager applet INTERFACE_GUARD
(config-applet)# event syslog pattern "Interface GigabitEthernet0/0, changed state to administratively down"
(config-applet)# action 1.0 cli command "enable"
(config-applet)# action 2.0 cli command "configure terminal"
(config-applet)# action 3.0 cli command "interface GigabitEthernet0/0"
(config-applet)# action 4.0 cli command "no shutdown"
(config-applet)# action 5.0 cli command "end"
(config-applet)# action 6.0 syslog msg "INTERFACE_GUARD restored GigabitEthernet0/0"
```
- Triggers on `administratively down` only / `no shutdown` cannot fix a link that is physically down
- The change is logged as `%SYS-5-CONFIG_I ... (EEM:INTERFACE_GUARD)`

**Troubleshooting: OSPF Neighbor Loss**
Collect OSPF state and email it when the adjacency drops
```text
(config)# event manager applet OSPF_DOWN
(config-applet)# event syslog pattern "Nbr 192.168.12.1 on GigabitEthernet0/0 from FULL to DOWN"
(config-applet)# action 1.0 cli command "enable"
(config-applet)# action 2.0 cli command "show ip ospf neighbor"
(config-applet)# action 3.0 mail server 192.0.2.25 to neteng@example.com from r2@example.com subject "OSPF neighbor down" body "$_cli_result"
```

**Data Collection: Nightly Backup**
Copy the running configuration to a TFTP server every night at 02:00
```text
(config)# event manager environment tftpserver tftp://192.0.2.50/
(config)# event manager environment filename R1.cfg
(config)# event manager applet NIGHTLY_BACKUP
(config-applet)# event timer cron cron-entry "0 2 * * *"
(config-applet)# action 1.0 cli command "enable"
(config-applet)# action 2.0 cli command "configure terminal"
(config-applet)# action 3.0 cli command "file prompt quiet"
(config-applet)# action 4.0 cli command "end"
(config-applet)# action 5.0 cli command "copy running-config $tftpserver$filename"
(config-applet)# action 6.0 cli command "configure terminal"
(config-applet)# action 7.0 cli command "no file prompt quiet"
(config-applet)# action 8.0 syslog priority informational msg "Configuration backed up"
```
- `file prompt quiet` suppresses the `copy` confirmation prompts / restored afterward

**Data Collection: Neighbor Count**
Count OSPF neighbors in state FULL on demand
```text
(config)# event manager applet NBR-REPORT
(config-applet)# event none
(config-applet)# action 1.0 cli command "enable"
(config-applet)# action 2.0 cli command "show ip ospf neighbor"
(config-applet)# action 3.0 set count 0
(config-applet)# action 4.0 foreach line "$_cli_result" "\n"
(config-applet)# action 4.1 regexp "FULL" "$line"
(config-applet)# action 4.2 if $_regexp_result eq 1
(config-applet)# action 4.3 increment count
(config-applet)# action 4.4 end
(config-applet)# action 4.5 end
(config-applet)# action 5.0 puts "NBR-REPORT full=$count"
# event manager run NBR-REPORT
```
- `"FULL"` is unanchored / `"^FULL"` never matches because each neighbor line starts with the neighbor ID

**Monitoring: IP SLA Failure**
React when an [[Networking/Operations/IP SLA#IP SLA Track Objects|IP SLA track object]] goes down
```text
(config)# track 1 ip sla 1 reachability
(config)# event manager applet IP_SLA_1_DOWN
(config-applet)# event track 1 state down
(config-applet)# action 1.0 syslog msg "IP SLA 1 is down"
```

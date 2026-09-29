---
type: command
domain: networking
status: draft
sources:
  - https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/eem/configuration/xe-16/eem-xe-16-book/eem-policy-cli.html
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
(config-applet)# event interface name <interface-name> parameter <counter-name> entry-op <operator> entry-val <value> entry-type value poll-interval <seconds>
(config-applet)# event track <object-number> state {up | down | any}
(config-applet)# event none
```
`<cron-entry>` uses the format minute, hour, day of month, month, day of week

## Actions
```text
(config-applet)# action <label> cli command "<command>"
(config-applet)# action <label> syslog [priority <level>] msg "<message>"
(config-applet)# action <label> mail server <server> to <recipient> from <sender> subject "<subject>" body "<body>"
(config-applet)# action <label> puts "<text>"
(config-applet)# action <label> set <variable-name> <value>
```

## Variables
```text
(config)# event manager environment <variable-name> <value>
```
Referenced in actions as `$<variable-name>`
- Cisco-defined variables begin with an underscore

|Email Variable|Holds|
|---|---|
|`_email_server`|SMTP server address or name|
|`_email_to`|Recipient address|
|`_email_from`|Sender address|
|`_email_cc`|Additional recipient addresses|

## Use Cases
**Configuration: Interface Recovery**
Re-enable an interface when its line protocol goes down
```text
(config)# event manager applet INTERFACE_DOWN
(config-applet)# event syslog pattern "Interface GigabitEthernet0/0, changed state to down"
(config-applet)# action 1.0 cli command "enable"
(config-applet)# action 2.0 cli command "configure terminal"
(config-applet)# action 3.0 cli command "interface GigabitEthernet0/0"
(config-applet)# action 4.0 cli command "no shutdown"
```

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

**Monitoring: IP SLA Failure**
React when an [[Networking/Operations/IP SLA#IP SLA Track Objects|IP SLA track object]] goes down
```text
(config)# track 1 ip sla 1 reachability
(config)# event manager applet IP_SLA_1_DOWN
(config-applet)# event track 1 state down
(config-applet)# action 1.0 syslog msg "IP SLA 1 is down"
```

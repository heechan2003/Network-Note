---
type: concept
domain: automation
status: draft
aliases:
  - EEM
  - Embedded Event Manager
sources:
  - https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/eem/configuration/xe-16/eem-xe-16-book/eem-policy-cli.html
  - https://www.cisco.com/c/en/us/td/docs/routers/ios/config/17-x/syst-mgmt/b-system-management/m_eem-policy-cli.html
  - https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/eem/command/eem-cr-book.pdf
commands:
  - "[[Networking/Cisco IOS/Commands/EEM (Cisco IOS)|EEM (Cisco IOS)]]"
---

# Embedded Event Manager (EEM)
On-box Cisco IOS automation framework that detects events on the device and runs predefined actions in response
- Runs entirely on the device / no external scripting engine or monitoring server
- EEM server registers policies and runs a policy when its event occurs
- Written as Applet or Tcl Policy: script stored in flash / more flexible logic

**Use Cases**
- Configuration: change device configuration in response to an event (e.g. re-enable an interface)
- Troubleshooting: collect output and alert when a problem occurs (e.g. an OSPF neighbor loss)
- Data collection: gather or back up information on a schedule (e.g. a nightly configuration backup)
- Monitoring: react to tracked objects such as IP SLA operations

## Event Detectors
Event detectors watch IOS subsystems such as syslog, the CLI, timers, interface counters, and tracked objects
- One event per applet

|Event|Triggers On|
|---|---|
|`syslog`|Syslog message matching a regular expression / optionally a number of occurrences within a period|
|`cli`|CLI command matching a regular expression|
|`timer watchdog`|Recurring interval|
|`timer countdown`|Single run after a delay|
|`timer cron`|Cron schedule|
|`timer absolute`|Specific date and time|
|`interface`|Interface counter crossing a threshold, e.g. `rxload`|
|`track`|Tracked object changing state, e.g. an IP SLA track object going down|
|`none`|Nothing / runs only when started manually with `event manager run`|

**CLI Event Synchronization**
- `sync yes`: the applet runs before the typed command / the applet's exit status decides whether the command runs
	- `_exit_status` 0 skips the typed command / 1 runs it after the applet
- `sync no`: the applet runs alongside the command
	- `skip yes` prevents the typed command from running

## Actions
Labels run in alphanumeric string order

| Action                       | Purpose                                                                |
| ---------------------------- | ---------------------------------------------------------------------- |
| `cli command`                | Runs an IOS command                                                    |
| `syslog`                     | Generates a syslog message with an optional priority                   |
| `mail`                       | Sends an email through an SMTP server                                  |
| `puts`                       | Prints text to the terminal                                            |
| `set`                        | Sets a variable                                                        |
| `regexp`                     | Matches a regular expression against a string / sets `$_regexp_result` |
| `if`, `foreach`, `increment` | Branches, loops over a string, counts                                  |
| Others                       | `reload`, `snmp-trap`, `wait`                                          |

## Applets
Policy configured directly in the CLI
- if-then logic: if the event occurs, run the actions in order
- Applet can call a Tcl script with a `cli command` action that runs `tclsh`

### CLI Session and Labels
- The applet's CLI session starts in user EXEC
	- the first actions must be `enable` then `configure terminal`
- With AAA command authorization, CLI actions fail unless the applet has a session username
- Labels are sorted as strings, not numbers: `10.0` runs after `1.0` and before `2.0`
	- decimal labels such as 1.0 and 2.0 leave room to insert 1.5 later

### Variables and Matching
- Variables are strings: `append` joins text
- `add` and the other arithmetic actions store the answer in `$_result`
- only `increment` changes the variable itself
- `$_cli_result` holds the output of the last `cli command` action, ending with the router prompt / used in syslog messages and email bodies
- `syslog` event patterns are case-sensitive, unanchored regular expressions / `$_syslog_msg` holds the triggering message
- Environment variables hold reusable values such as the SMTP server or TFTP server / referenced as `$name`

### Running and Output
- Syntax is checked when the applet registers on leaving applet mode
	- logic errors fail silently and show only in `show event manager history events`
- Only an `event none` applet can be started with `event manager run`
	- including from another applet's `cli command`
- `syslog msg` logs as `%HA_EM-6-LOG: <applet>: <message>` / severity 6 unless `priority` is set, so a destination's logging level can hide it
- `puts` prints to the terminal of a manually run applet
	- an asynchronous applet's `puts` goes to syslog


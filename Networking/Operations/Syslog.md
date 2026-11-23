---
type: concept
domain: networking
status: reviewed
commands:
  - "[[Networking/Cisco IOS/Commands/Logging (Cisco IOS)|Logging (Cisco IOS)]]"
---

# Syslog
Syslog is a family of standards and implementations for event-message logging
- Messages displayed in CLI / saved in device's RAM / Sent to external Syslog server

## Message Format
![[Attachments/Networking/Syslog/Exported image 20260724140615-0.png|Seq time stamp facilityseverity MNEMONIC descripti...]]![[Attachments/Networking/Syslog/Exported image 20260724140616-1.png|Feb 11 030255.304 LINK3UPDOWN Interface GigabitEth...]]
- seq, time stamp might not be displayed

|Message Field|Description|
|---|---|
|seq|Order/sequence of the message|
|timestamp|Time the message was generated|
|facility|process on the device that generated the message|
|severity|severity of the logged event|
|MNEMONIC|short code for the message, indicates what happened|
|description|Detailed information about the event being reported|
### Timestamps
Timestamps are how one event is correlated across several devices' logs
- Only works when device clocks are synchronized (e.g. NTP)
- Timestamps must use the system clock (`datetime`)

### Severity Levels
Configuring a level logs that level and every more severe level
![[Attachments/Networking/Syslog/Exported image 20260724140618-2.png|Level Keyword Description 0 Emergency System is un...]]

### Line
| Logging Destination | Behavior                                                                                                                     |
| ------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| Console Line        | Message displayed in the CLI when connected to the device via console port                                                   |
| VTY Line            | Message displayed in the CLI when connected to the device via Telnet/SSH                                                     |
| Buffer              | Messages saved to RAM according to the configured severity threshold and buffer size                                         |
| External server     | Traditional syslog commonly uses UDP 514; reliable TCP transports and TLS-protected syslog are also available when supported |

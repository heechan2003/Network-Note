---
type: concept
domain: networking
status: imported
---

# Syslog

insdustry standard protocol for message logging

- Messages displayed in CLI / saved in device's RAM / Sent to external Syslog server
 
## Message Format

![[Attachments/Networking/Syslog/Exported image 20260724140615-0.png|Seq time stamp facilityseverity MNEMONIC descripti...]] ![[Attachments/Networking/Syslog/Exported image 20260724140616-1.png|Feb 11 030255.304 LINK3UPDOWN Interface GigabitEth...]]

- seq, time stamp might not be displayed

|   |   |
|---|---|
|seq|Order/sequence of the message|
|timestamp|Time the message was generated|
|facility|process on the device that generated the message|
|severity|severity of the logged event|
|MNEMONIC|short code for the message, indicates what happened|
|description|detailed infor about the event being reported|
 
### Security Levels

![[Attachments/Networking/Syslog/Exported image 20260724140618-2.png|Level Keyword Description 0 Emergency System is un...]]  

### Line

|   |   |
|---|---|
|Console Line|Message displayed in the CLI when connected to the device via console port|
|VTY Line|Message displayed in the CLI when connected to the device via Telnet/SSH|
|Buffer|Messages saved to RAM, all messages (level 0 - level 7) are displayed|
|External Server|Configure the device to send Syslog messages to an external server / UDP 514|

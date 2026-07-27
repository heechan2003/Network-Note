---
type: command
domain: networking
status: imported
---

# NTP (Cisco IOS)

```text
sh clock
```

```text
Asterisk * means time is not authoritative
```

```text
sh ntp associations  
sh ntp status  
sh clock detail
```
 
```text
clock timezone timezone hour-difference-from-UTC: configure time with timezone  
clock set: configure software time  
calendar set: configure hardware time
```
 
```text
clock update-calendar: sync calendar to clock  
clock read-calendar: sync clock to calendar
```
 
// Global Configuration Mode  
ntp source loopback-interface-name: configure interface that sends out ntp packets

```text
Configured with loopback interface
```
 
```text
ntp server host [prefer]: configure ntp server of the client
```
 
```text
ntp master: configure as ntp server
```

```text
default stratum is 8 for server, 7 for local reference clock
```

```text
ntp peer ref-clock-host: configure ntp symmetric active mode
```
 
```text
ntp authenticate: enable ntp authentication  
ntp authentication-key key-number md5 key: create NTP authentication key  
ntp trusted-key key-number: specify trusted key  
ntp server ip-addr key key-number: use key to configure ntp server from client
```

![[Attachments/Networking/NTP (Cisco IOS)/Exported image 20260724103157-0.png|R3configntp authenticate R3configntp authenticatio...]]

```
sh clock
```

```
Asterisk * means time is not authoritative
```

```
sh ntp associations  
sh ntp status  
sh clock detail
```
 
```
clock timezone timezone hour-difference-from-UTC: configure time with timezone  
clock set: configure software time  
calendar set: configure hardware time
```
 
```
clock update-calendar: sync calendar to clock  
clock read-calendar: sync clock to calendar
```
 
// Global Configuration Mode  
ntp source loopback-interface-name: configure interface that sends out ntp packets

```
Configured with loopback interface
```
 
```
ntp server host [prefer]: configure ntp server of the client
```
 
```
ntp master: configure as ntp server
```

```
default stratum is 8 for server, 7 for local reference clock
```

```
ntp peer ref-clock-host: configure ntp symmetric active mode
```
 
```
ntp authenticate: enable ntp authentication  
ntp authentication-key key-number md5 key: create NTP authentication key  
ntp trusted-key key-number: specify trusted key  
ntp server ip-addr key key-number: use key to configure ntp server from client
```

![R3configntp authenticate R3configntp authenticatio...](Exported%20image%2020260724103157-0.png)
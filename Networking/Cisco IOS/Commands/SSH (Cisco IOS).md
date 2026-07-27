---
type: command
domain: networking
status: imported
---

# SSH (Cisco IOS)

```text
terminal monitor: display syslogs when connect device via telnet or ssh
```
 
// Global Configuration Mode  
line {console line-num | vty start-line-num end-line-num} : Configure line
 
```text
crypto key generate rsa: SSH requires hostname, domain name configured / generated RSA key
```
 
```text
// Line Configuration Mode:  
password password: Configure line's password  
login: enable user login with configured password to access CLI via console port  
login local: enable user login with one of configured username
```
 
```text
exec-timeout minute second: log out from console after inactivity
```
 
```text
transport input [option]: allows connection to the line
```

```text
telent
```

```text
ssh
```

```text
telnet ssh
```

```text
all
```

```text
none
```
 
```text
access-class access-list-num in: apply ACL to the line
```
 ![[Attachments/Networking/SSH (Cisco IOS)/Exported image 20260724103207-0.png|SW1 configenable secret ccna SW1 configusername je...]]

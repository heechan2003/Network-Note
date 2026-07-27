```
terminal monitor: display syslogs when connect device via telnet or ssh
```
 
// Global Configuration Mode  
line {console line-num | vty start-line-num end-line-num} : Configure line
 
```
crypto key generate rsa: SSH requires hostname, domain name configured / generated RSA key
```
 
```
// Line Configuration Mode:  
password password: Configure line's password  
login: enable user login with configured password to access CLI via console port  
login local: enable user login with one of configured username
```
 
```
exec-timeout minute second: log out from console after inactivity
```
 
```
transport input [option]: allows connection to the line
```

```
telent
```

```
ssh
```

```
telnet ssh
```

```
all
```

```
none
```
 
```
access-class access-list-num in: apply ACL to the line
```
 ![SW1 configenable secret ccna SW1 configusername je...](Exported%20image%2020260724103207-0.png)
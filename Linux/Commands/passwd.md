---
type: command
domain: linux
status: imported
---

# passwd

passwd - changes user's password, manage password info of other accounts
 
## Syntax:

```bash
chown [options] username
```
 
## Options:

```text
-d: removes user's password  
-l: lock specified account, disable password login  
-u: unlock specified account, enable password login  
-e: forces user to change the password the next time they log in
```
 
## Examples:

```text
passwd: change own password
```

```text
sudo passwd username1: root user to change the password for username1
```

```bash
sudo passwd -e username1
```
 
## Notes:

- Requires Authority: sudo commad
- Password information is stored in /etc/shadow, readable only by the root user

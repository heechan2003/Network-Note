---
type: command
domain: foundations
status: reviewed
---

# passwd
`passwd` changes a user's password and, with sufficient privileges, manages password state for other accounts.
 
## Syntax:
```bash
passwd [options] [username]
```
 
## Options:
```text
-d: delete the password, leaving the account passwordless; whether login is then possible depends on authentication policy
-l: lock the password; this does not disable other authentication methods such as SSH keys
-u: unlock the password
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
- Managing another user's password normally requires root privileges.
- Password information is stored in /etc/shadow, readable only by the root user

---
type: command
domain: foundations
status: reviewed
---

# adduser
`adduser` is a Debian-family front end for creating or modifying user accounts and groups.
 
## Syntax:
```bash
adduser [options] username
```
 
## Options:
```text
--system: creates a low-privilege system user
```
 
## Examples:
```bash
sudo adduser username1
```
 
## Notes:
- Creating an account normally requires root privileges, commonly obtained with `sudo`.
- For a regular user, defaults are controlled by `/etc/adduser.conf`; they commonly include creating a home directory, assigning available UID/GID values, and prompting for a password.

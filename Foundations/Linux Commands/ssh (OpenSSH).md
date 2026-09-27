---
type: command
domain: foundations
status: reviewed
aliases:
  - ssh
---

# ssh (OpenSSH)
OpenSSH `ssh` provides encrypted remote login and command execution.
 
## Syntax:
```bash
ssh [options] username@host [command]
```
 
## Options:
```text
-p PORT  
-i FILE  
-v :verbose mode
```
 
## Examples:
```bash
ssh -p 2220 user@remote.example.com
```

```bash
ssh -i ~/.ssh/id_rsa user@remote.example.com
```

```bash
ssh user@remote.example.com "ls -la ~/Projects"
```
  
## Notes:
- Default port is 22
- Store aliases in ~/.ssh/config for convenience

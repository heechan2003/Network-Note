---
type: command
domain: linux
status: imported
aliases:
  - ssh
---

# ssh (OpenSSH)

SSH - Secure shell, remote login and command execution
 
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
ssh -p 2220 kangheechan@remote.example.com
```

```bash
ssh -i ~/.ssh/id_rsa kangheechan@remote.example.com
```

```bash
ssh kangheechan@remote.example.com "ls -la ~/Projects"
```
  
## Notes:

- Default port is 22
- Store aliases in ~/.ssh/config for convenience

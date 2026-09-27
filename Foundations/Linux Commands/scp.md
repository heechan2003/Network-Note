---
type: command
domain: foundations
status: reviewed
---

# scp
OpenSSH `scp` securely copies files between local and remote systems. Current OpenSSH versions use the SFTP protocol over an SSH connection by default.
 
## Syntax:
```bash
scp [options] source target
```
 
## Options:
```text
-P PORT: connect to the specified SSH port
-p: preserve modification times, access times, and permission modes
-i FILE  
-r: Recursively copy directories  
-v: verbose mode
```
 
## Examples:
```bash
scp -P 2220 ~/Documents/file.txt user@remote.example.com:~/backup/
```

```bash
scp -i ~/.ssh/id_rsa ~/Documents/file.txt user@remote.example.com:~/backup/
```

```bash
scp -r ~/Projects user@remote.example.com:~/backup/
```
 
## Notes:
- Default port is 22
- Store aliases in ~/.ssh/config for convenience
- -r when copying folders, otherwise files are copied
- Ensure the remote directory exists; create it separately if needed.

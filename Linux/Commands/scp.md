---
type: command
domain: linux
status: imported
---

# scp

SCP - Secure copy, transfer files between local and remote systems over ssh
 
## Syntax:

```bash
scp [options] source target
```
 
## Options:

```text
-p PORT  
-i FILE  
-r: Recursively copy directories  
-v: verbose mode
```
 
## Examples:

```bash
scp -P 2220 ~/Documents/file.txt kangheechan@remote.example.com:~/backup/
```

```bash
scp -i ~/.ssh/id_rsa ~/Documents/file.txt kangheechan@remote.example.com:~/backup/
```

```bash
scp -r ~/Projects kangheechan@remote.example.com:~/backup/
```
 
## Notes:

- Default port is 22
- Store aliases in ~/.ssh/config for convenience
- -r when copying folders, otherwise files are copied
- Ensure remote directory exsist, use mkdir -p first

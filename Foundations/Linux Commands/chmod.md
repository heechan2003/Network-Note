---
type: command
domain: foundations
status: reviewed
---

# chmod
`chmod` controls read, write, and execute permission bits for the owner, group, and others on files and directories in Unix-like systems.
 
## Syntax:
```bash
chmod [options] mode file
```
 
## Permissions:
```text
r: Read: 4  
w: Write: 2  
x: Execute: 1
```
 
```text
# categories  
u: user / owner  
g: group  
o: other  
a: all
```
 
```text
# numerics  
777: user: rwx, group: rwx, others: rwx  
755: user: rwx, group: r-x, others: r-x  
700: user: rwx, group, others: ---  
644: user: rw-, group: r--, others: r--
```
 
## Options:
```text
-R: apply changes to all files and directories recursively
```
 
## Examples:
```bash
chmod u+x script.sh
```

```bash
chmod o-rwx secret.txt
```

```bash
chmod 700 secret.txt
```
 
## Notes:
- Directories require execute (`x`) permission to be traversed
- Combine with ls -l to check permissions visually
- Used in scripts to make scripts executable

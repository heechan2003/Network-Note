chmod - Control read, write, and execute permissions for user, group and others on files and directories in a Unix-like systems
 
### Syntax:

```
chmod [options] mode file
```
 
### Permissions:

```
r: Read: 4  
w: Write: 2  
x: Execute: 1
```
 
```
# categories  
u: user / owner  
g: group  
o: other  
a: all
```
 
```
# numerics  
777: user: rwx, group: rwx, others: rwx  
755: user: rwx, group: r-x, others: r-x  
700: user: rwx, group, others: ---  
644: user: rw-, group: r--, others: r--
```
 
### Options:

```
-R: apply changes to all files and directories recursively
```
 
### Examples:

```
chmod u+x script.sh
```

```
chmod o-rwx secret.txt
```

```
chmod 700 secret.txt
```
 
### Notes:

- Directories require execute (x) to be accessible
- Combine with ls -l to check permissions visually
- Used in scripts to make scripts executable
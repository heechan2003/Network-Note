---
type: command
domain: foundations
status: reviewed
---

# grep
grep - search for patterns in files or input streams
 
## Syntax:
```bash
grep [options] pattern [file...]
```
 
## Options:
```text
-i: case-insensitive search  
-r: recursive search in directories  
-v: invert match  
-n: show line numbers of matches  
-c: count number of matching lines  
-l: list only filenames with matches  
-E: use extended regex
```
 
## Examples:
```bash
grep "ERROR" logfile.log
```

```bash
grep -v "INFO" logfile.log
```

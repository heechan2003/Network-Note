---
type: command
domain: linux
status: imported
---

# sed

sed - Stream editor for filtering and transforming text
 
## Syntax:

```bash
sed [options] 'command' [file...]
```
 
## Command:

```text
s/pattern/replacement/: substitute first occurrence of pattern per line  
s/pattern/replacement/g: substitute all occurrences in a line  
d: delete matching lines  
p: print matching lines (used with -n)  
i: insert text before a line  
a: append text after a line
```
 
## Options:

```text
-i: edit file in-place (Overwrite original)  
-e: multiple commands in one invocation  
-f \<file\>: read commands from a file  
-E: use extended regex  
-n: Suppress automatic printing
```
 
## Examples:

```bash
sed 's/foo/bar/' file.txt
```

```bash
sed -n '/ERROR/p' logfile.log
```

```bash
sed -e 's/foo/bar/g' -e '/DEBUG/d' file.txt
```
 
## Notes:

- Used with piplelines for text processing

sed - Stream editor for filtering and transforming text
 
### Syntax:

```
sed [options] 'command' [file...]
```
 
### Command:

```
s/pattern/replacement/: substitute first occurrence of pattern per line  
s/pattern/replacement/g: substitute all occurrences in a line  
d: delete matching lines  
p: print matching lines (used with -n)  
i: insert text before a line  
a: append text after a line
```
 
### Options:

```
-i: edit file in-place (Overwrite original)  
-e: multiple commands in one invocation  
-f \<file\>: read commands from a file  
-E: use extended regex  
-n: Suppress automatic printing
```
 
### Examples:

```
sed 's/foo/bar/' file.txt
```

```
sed -n '/ERROR/p' logfile.log
```

```
sed -e 's/foo/bar/g' -e '/DEBUG/d' file.txt
```
 
### Notes:

- Used with piplelines for text processing
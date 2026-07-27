grep - search for patterns in files or input streams
 
### Syntax:

```
grep [options] pattern [file...]
```
 
### Options:

```
-i: case-insensitive search  
-r: recursive search in directories  
-v: invert match  
-n: show line numbers of matches  
-c: count number of matching lines  
-l: list only filenames with matches  
-E: use extended regex
```
 
### Examples:

```
grep "ERROR" logfile.log
```

```
grep -v "INFO" logfile.log
```
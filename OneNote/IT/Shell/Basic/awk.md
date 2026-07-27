awk - pattern scanning and processing language for text files and streams
 
### Syntax:

```
awk [options] 'pattern { action }' file
```
 
### Basics:

```
$1, $2 ...: Fields (columns) in a line  
$0: entire line  
NR: current line number  
NF: number of fields in current line
```
 
### Options:

```
-F \<delimiter\>: set input field separator (default is space)  
-v var=value: assign variable before execution  
-f \<file\>: Execute awk program from file
```
 
### Examples:

```
awk '{ print $1 }' file.txt
```

```
awk -F, '{ print $1, $3 }' data.csv
```

```
awk '{ sum += $3 } END { print sum }' file.txt
```
 
### Notes:

- Useful for log analysis, CSV processing and reports
- Any text that can be parsed line by line
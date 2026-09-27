---
type: command
domain: foundations
status: reviewed
---

# awk
awk - pattern scanning and processing language for text files and streams
 
## Syntax:
```bash
awk [options] 'pattern { action }' file
```
 
## Basics:
```text
$1, $2 ...: Fields (columns) in a line  
$0: entire line  
NR: current line number  
NF: number of fields in current line
```
 
## Options:
```text
-F \<delimiter\>: set the input field separator (the default treats runs of spaces and tabs as separators)
-v var=value: assign variable before execution  
-f \<file\>: Execute awk program from file
```
 
## Examples:
```bash
awk '{ print $1 }' file.txt
```

```bash
awk -F, '{ print $1, $3 }' data.csv
```

```bash
awk '{ sum += $3 } END { print sum }' file.txt
```
 
## Notes:
- Useful for log analysis, CSV processing and reports
- Any text that can be parsed line by line

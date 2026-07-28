---
type: command
domain: linux
status: imported
---

# date

date - prints or sets the system date and time
 
## Syntax:

```bash
date [options] [+format]
```
 
## Options:

```text
-d: --date STRING: display date specified by STRING  
-s: --set STRING: sets the system time to the time specified by STRING
```
 
## Format:

```text
%Y, %m, %d: year, month, day  
%F: YYYY-MM-DD
```
 
## Examples:

```text
date +%Y-%m-%d: date in YYYY-MM-DD format
```

```text
date -d "next Friday" +%A: displays the weekday name for the upcoming Friday
```
 
## Notes:

- Requires authority for -s, --set: sudo command

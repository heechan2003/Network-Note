date - prints or sets the system date and time
 
### Syntax:

```
sed [options] [+format]
```
 
### Options:

```
-d: --date STRING: display date specified by STRING  
-s: --set STRING: sets the system time to the time specified by STRING
```
 
### Format:

```
%Y, %m, %d: year, month, day  
%F: YYYY-MM-DD
```
 
### Examples:

```
date +%Y-%m-%d: date in YYYY-MM-DD format
```

```
date -d "next Friday" +%A: displays the weekday name for the upcoming Friday
```
 
### Notes:

- Requires authority for -s, --set: sudo command
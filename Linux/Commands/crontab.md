---
type: command
domain: linux
status: imported
---

# crontab

crontab - manages a user's crontab file
 
## Syntax:

```bash
crontab [options]
```
 
## Options:

```text
-e: edits the current user's crontab file  
-l: list the contents of the current user's crontab file  
-r: removes the entire crontab file for the current user, deleting all scheduled jobs  
-u: allows the root user to manage the crontab for a specified username
```
 
## Crontab Entry Format (The Six Fields):

```text
[Minute] [Hour] [Day_of_Month] [Month] [Day_of_Week] [Command_to_Execute]
```
 
## Special Characters:

|   |   |   |
|---|---|---|
|*|Wildcard: matches all possible values for that field|* * * * * (Every minute, Every day)|
|,|List: separates multiple specific values|0,30 * * * * (At the 0 and 30 minute mark of every hour)|
|-|Ranges: specifies an inclusive range of values|9-17, * * * * (Every hour from 9AM to 5PM)|
|/|Step: used to specify a run interval|* /5 * * * * (Run every 5 minutes)|
   

## Examples:

```bash
crontab -l
```

```text
30 2 * * * command.sh: runs the script at 2:30AM every day
```
 
## Notes:

- Logging: cronjobs usually run silently and do not display output. It is best practice to redirect output to a log file for troubleshooting
- PATH/Environment: cronjobs run witha minimal set of environment variables, always use full, abolut paths for commands
- Special Strings: @daily, @hourly, @reboot instead asterisks

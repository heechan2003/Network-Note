---
type: command
domain: foundations
status: reviewed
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
 
## Crontab Entry Format
```text
[Minute] [Hour] [Day_of_Month] [Month] [Day_of_Week] [Command_to_Execute]
```

A user crontab has five time-and-date fields followed by the command. A system crontab such as `/etc/crontab` also includes a username field before the command.
 
## Special Characters:
|Character|Meaning|Example|
|---|---|---|
|*|Wildcard: matches all possible values for that field|`* * * * *` (every minute)|
|,|List: separates multiple specific values|`0,30 * * * *` (at minutes 0 and 30 of every hour)|
|-|Range: specifies an inclusive range of values|`0 9-17 * * *` (on the hour from 09:00 through 17:00)|
|/|Step: selects values at an interval|`*/5 * * * *` (every five minutes)|
   

## Examples:
```bash
crontab -l
```

```text
30 2 * * * command.sh: runs the script at 2:30AM every day
```
 
## Notes:
- Logging: Cron jobs have no interactive terminal. How output is mailed, logged, or discarded depends on the cron implementation and system configuration.
- PATH/Environment: Cron jobs run with a limited environment. Set required variables explicitly and use absolute paths where appropriate.
- Special strings such as `@daily`, `@hourly`, and `@reboot` are supported by common cron implementations but are not part of the portable five-field syntax.

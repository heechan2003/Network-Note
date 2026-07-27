---
type: command
domain: linux
status: imported
aliases:
  - screen
---

# GNU Screen

screen - allows you to run multiple terminal sessions in a single window, detach and reattach sessions, and keep processes running even after clossing terminal
 
## Syntax:

```bash
screen [options] [session_name]
```
 
## Options:

```text
-ls: list running sessions  
-r [session_name]: reattach to session
```
 
```text
# command  
Ctrl + A and
```

```text
C: create screen
```

```text
N: switch screen
```

```text
D: detach all screen
```
 
## Examples:

```bash
screen -ls
```

```bash
screen -r backup
```
 
## Notes:

- Use named sessions for easier management -S
- Useful for long-running SSH commands, scripts or severe tasks

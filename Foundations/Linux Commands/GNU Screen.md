---
type: command
domain: foundations
status: reviewed
aliases:
  - screen
---

# GNU Screen
GNU Screen is a terminal multiplexer that runs multiple terminal sessions, supports detaching and reattaching, and lets programs continue after the controlling terminal disconnects.
 
## Syntax:
```bash
screen [options] [command [arguments]]
```
 
## Options:
```text
-ls: list running sessions  
-S session_name: set the name of a new session
-r [session_name]: reattach to session
```
 
```text
# Default command prefix
Ctrl-a
```

```text
c: create a new window
```

```text
n: switch to the next window
```

```text
d: detach the current Screen session
```
 
## Examples:
```bash
screen -ls
```

```bash
screen -S backup
```

```bash
screen -r backup
```
 
## Notes:
- Use `-S` to create a named session for easier management.
- Useful for long-running SSH commands, scripts, or server tasks.

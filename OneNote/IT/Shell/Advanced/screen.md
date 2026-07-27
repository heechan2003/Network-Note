screen - allows you to run multiple terminal sessions in a single window, detach and reattach sessions, and keep processes running even after clossing terminal
 
### Syntax:

```
screen [options] [session_name]
```
 
### Options:

```
-ls: list running sessions  
-r [session_name]: reattach to session
```
 
```
# command  
Ctrl + A and
```

```
C: create screen
```

```
N: switch screen
```

```
D: detach all screen
```
 
### Examples:

```
screen -ls
```

```
screen -r backup
```
 
### Notes:

- Use named sessions for easier management -S
- Useful for long-running SSH commands, scripts or severe tasks
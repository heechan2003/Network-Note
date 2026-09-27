---
type: command
domain: foundations
status: reviewed
---

# which
`which` searches directories in `PATH` for executable files matching a command name.
 
## Syntax:
```bash
which [options] command
```
 
## Options:
```text
-a: prints all matching executables in the PATH
```
 
## Examples:
```text
which -a cat: display all possible locations for cat command
```
 
## Notes:
- `which` does not reliably describe shell aliases, functions, or built-ins. In a POSIX shell, `command -v NAME` is often the more complete lookup.

---
type: command
domain: linux
status: imported
---

# which

which - locates the executable file associated with given command
 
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

- PATH variable: which only searches directories listed in the $PATH environment

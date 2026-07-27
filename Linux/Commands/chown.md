---
type: command
domain: linux
status: imported
---

# chown

chown - changes the owner of a file or directory, and optionally its group
 
## Syntax:

```bash
chown [options] owner[:group] file
```

```text
owner: username or numeric user ID (UID)
```

```text
group: group name or numeric group ID (GID)
```
 
## Options:

```text
-R: apply changes to all files and directories recursively
```
 
## Examples:

```bash
chown username example.c
```

```bash
chown :groupname example.c
```

```bash
chown username:groupname example.c
```
 
## Notes:

- Requires Authority: sudo commad

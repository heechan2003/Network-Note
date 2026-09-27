---
type: command
domain: foundations
status: reviewed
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
- Changing a file's owner normally requires root privileges. An unprivileged owner may be allowed to change the file's group to one of that user's supplementary groups.

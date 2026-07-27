chown - changes the owner of a file or directory, and optionally its group
 
### Syntax:

```
chown [options] owner[:group] file
```

```
owner: username or numeric user ID (UID)
```

```
group: group name or numeric group ID (GID)
```
 
### Options:

```
-R: apply changes to all files and directories recursively
```
 
### Examples:

```
chown username example.c
```

```
chown :groupname example.c
```

```
chown username:groupname example.c
```
 
### Notes:

- Requires Authority: sudo commad
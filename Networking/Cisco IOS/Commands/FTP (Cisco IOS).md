---
type: command
domain: networking
status: reviewed
---

# FTP (Cisco IOS)
Cisco IOS commands for file transfer with [[Networking/Application/FTP and TFTP|FTP and TFTP]].

## Storage
```text
# sh file systems
```

Common `Type` values in the output:

|Type|Meaning|
|---|---|
|`disk`|Storage devices such as flash memory|
|`opaque`|Internal functions|
|`nvram`|Internal NVRAM|
|`network`|External file systems|
- `# sh version`: show the IOS version
- `# sh flash`: show flash storage

## Copy
- `# copy <source> <destination>`: copy files

```text
# copy tftp: flash:
```

1. Enter the TFTP server IP address.
2. Enter the filename on the server.

## Deletion
- `# delete <file-path>`: delete a file

## Boot Image
- `(config)# boot system <file-path>`: configure the IOS image used to boot

## Credentials
- `(config)# ip ftp username <username>`: configure the username used when connecting to an FTP server
- `(config)# ip ftp password <password>`: configure the password used when connecting to an FTP server

FTP and TFTP do not protect file contents or credentials in transit. Prefer a
supported authenticated and encrypted transfer method such as SCP for
production administration, and verify image integrity before changing boot
configuration. The `delete` command is destructive; confirm the exact
filesystem path and a recovery image first.

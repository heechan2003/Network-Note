---
type: command
domain: networking
status: reviewed
---

# FTP (Cisco IOS)

```text
sh file systems
```

- ```text
    type
    ```
    
    ```text
    disk: storage devices such as flash memory
    ```
    
    ```text
    opaque: internal functions
    ```
    
    ```text
    nvram: internal nvram
    ```
    
    ```text
    network: external file systems
    ```
    
 
```text
sh version: show IOS version  
sh flash: show flash storage
```
 
```text
copy source destination: copy files
```

- ```text
    copy tftp: flash:
    ```
    
    ```text
    enter TFTP server IP
    ```
    
    ```text
    Enter the file name on the server
    ```
    
 
```text
delete filepath: delete file
```
 
// Global Configuration Mode  
boot system filepath: configure filepath (IOS file) used to boot
 
```text
ip ftp username username: configure username that the device will be using when connecting to an FTP server  
ip ftp password <password>: configure the password used when connecting to an FTP server
```

FTP and TFTP do not protect file contents or credentials in transit. Prefer a
supported authenticated and encrypted transfer method such as SCP for
production administration, and verify image integrity before changing boot
configuration. The `delete` command is destructive; confirm the exact
filesystem path and a recovery image first.

---
type: command
domain: networking
status: imported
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
    netowrk: external file systems
    ```
    
 
```text
sh version: show IOS version  
sh flash: show flash storage
```
 
```text
copy source destination: copy files
```

- ```text
    copy tftp flash Copy file from tftp server to flash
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
ip ftp password password: configure password that the device will be using when connecting to an FTP server
```

---
type: command
domain: networking
status: imported
---

# Port Security (Cisco IOS)

```text
sh port-security
```
 
```text
sh port-security interface-name: port-security details of an interface
```

```text
Status: Secure-up / Secure-shutdown
```

- ```text
    Aging Time: Secure MAC addresses aging time
    ```
    
    ```text
    0 by default
    ```
    
- ```text
    Aging Type
    ```
    
    ```text
    Absolute: Aging timer starts when secure MAC address is learned, removed after timer expires
    ```
    
    ```text
    Inactivity: Same as Absoulte, Timer resets if frame is received from that MAC address
    ```
    
 
```text
sh mac address-table secure:
```

- ```text
    Type
    ```
    
    ```text
    STATIC: Sticky and Static secure MAC addresses
    ```
    
    ```text
    DYNAMIC: dynamically-learned secure MAC addresses
    ```
    

// Interface Configuration Mode
 
```text
sw port-security: Enable port-security
```

```text
Can be configured on both access and trunk / Must be configured manually first
```
 
```text
sw port-security mac-address mac-address: configure authorized mac-address to interface
```
 
```text
sw port-security maximum number: configure maximum number of secure MAC addresses
```
 
```text
sw port-security violation [options]: Configure violation mode
```

```text
restrict
```

```text
protect
```
 
```text
sw port-security aging time minutes: configure secure MAC addresses aging time
```
 
```text
sw port-security aging type {absolute | inactivity}: cofigure aging type
```

```text
absolute by default
```
 
```text
sw port-security aging static: disable manual secure MAC address configuration by default
```
 
```text
sw port-security mac-address sticky: all dynamically learned secure MAC addresses will be added to the running config
```

```text
these addresses never age out / save config to make them permanent
```
 
```text
shutdown, no shutdown: re-enable interface
```

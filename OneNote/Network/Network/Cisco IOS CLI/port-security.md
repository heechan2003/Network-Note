```
sh port-security
```
 
```
sh port-security interface-name: port-security details of an interface
```

```
Status: Secure-up / Secure-shutdown
```

- ```
    Aging Time: Secure MAC addresses aging time
    ```
    
    ```
    0 by default
    ```
    
- ```
    Aging Type
    ```
    
    ```
    Absolute: Aging timer starts when secure MAC address is learned, removed after timer expires
    ```
    
    ```
    Inactivity: Same as Absoulte, Timer resets if frame is received from that MAC address
    ```
    
 
```
sh mac address-table secure:
```

- ```
    Type
    ```
    
    ```
    STATIC: Sticky and Static secure MAC addresses
    ```
    
    ```
    DYNAMIC: dynamically-learned secure MAC addresses
    ```
    

// Interface Configuration Mode
 
```
sw port-security: Enable port-security
```

```
Can be configured on both access and trunk / Must be configured manually first
```
 
```
sw port-security mac-address mac-address: configure authorized mac-address to interface
```
 
```
sw port-security maximum number: configure maximum number of secure MAC addresses
```
 
```
sw port-security violation [options]: Configure violation mode
```

```
restrict
```

```
protect
```
 
```
sw port-security aging time minutes: configure secure MAC addresses aging time
```
 
```
sw port-security aging type {absolute | inactivity}: cofigure aging type
```

```
absolute by default
```
 
```
sw port-security aging static: disable manual secure MAC address configuration by default
```
 
```
sw port-security mac-address sticky: all dynamically learned secure MAC addresses will be added to the running config
```

```
these addresses never age out / save config to make them permanent
```
 
```
shutdown, no shutdown: re-enable interface
```
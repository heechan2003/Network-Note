```
sh spanning-tree
```

- ```
    Root ID: Root Bridge Informations
    ```
    
    ```
    Priority
    ```
    
    ```
    MAC-Address
    ```
    
    ```
    Timer
    ```
    

```
Bridge ID: Own Bridge Informations
```

- ```
    Interfaces
    ```
    
    ```
    Role
    ```
    
    - ```
        Status
        ```
        
        ```
        BKN: Broken
        ```
        
        ```
        FWD: Forwarding
        ```
        
    
    ```
    Cost
    ```
    
    ```
    Priority Number
    ```
    
    - ```
        Type
        ```
        
        ```
        ROOT_INC: Root Inconsistent, disabled by root guard
        ```
        
        ```
        LOOP_INC: Loop Incosistent, disabled by loop guard
        ```
        
 
```
sh spanning-tree summary
```

```
VLAN stp list
```
 
// Global Configuration Mode
 
```
spanning-tree vlan [vlan-number] root primary: sets the STP priority to 24576, if another switch already has priority lower than 24576, sets the switch prirority to 4096
```

```
spanning-tree vlan [vlan-number] priority 0: Always the root bridge
```

```
spanning-tree vlan [vlan-number] root secondary
```
 
// Interface Configuration Mode  
spanning-tree \<vlan\> [vlan-number] cost [cost-number]: increase cost of interface on specific vlan
 
```
spanning-tree portfast: enables portfast on all access ports
```

```
default: for enabling globlally on global conf mode
```

```
spanning-tree portfast disable: disable portfast on interface  
spanning-tree portfast trunk: enable portfast on trunk ports
```
 
```
spanning-tree bpduguard enable: enable BPDU guard on all portfast-enabled interfaces
```

```
default: for enabling globlally on global conf mode
```
 
```
spanning-tree bpdufilter enable: Disables STP on the port (Doesn't send, ignores BPDUs)
```

```
default: for enabling globlally on global conf mode (safer option)
```

```
spanning-tree bpdufilter dsiable: Disable on specific ports
```
 
```
spanning-tree linktype [options]: Configure link type on interfaces
```

```
edge
```

```
point-to-point / P2p by default
```

```
shared / Shr by default connected to Hub
```
 
```
// Root Guard, Loop Guard are mutually exclusive  
// More specific configuration takes effect
```
 
```
spanning-tree guard root: enables Root guard on a port
```
 
```
spanning-tree guard loop: enable loop guard on port
```

```
default: for enabling globlally on global conf mode
```

```
spanning-tree guard none: disable it on specific ports
```
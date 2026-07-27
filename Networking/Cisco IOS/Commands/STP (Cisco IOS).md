---
type: command
domain: networking
status: imported
---

# STP (Cisco IOS)

```text
sh spanning-tree
```

- ```text
    Root ID: Root Bridge Informations
    ```
    
    ```text
    Priority
    ```
    
    ```text
    MAC-Address
    ```
    
    ```text
    Timer
    ```
    

```text
Bridge ID: Own Bridge Informations
```

- ```text
    Interfaces
    ```
    
    ```text
    Role
    ```
    
    - ```text
        Status
        ```
        
        ```text
        BKN: Broken
        ```
        
        ```text
        FWD: Forwarding
        ```
        
    
    ```text
    Cost
    ```
    
    ```text
    Priority Number
    ```
    
    - ```text
        Type
        ```
        
        ```text
        ROOT_INC: Root Inconsistent, disabled by root guard
        ```
        
        ```text
        LOOP_INC: Loop Incosistent, disabled by loop guard
        ```
        
 
```text
sh spanning-tree summary
```

```text
VLAN stp list
```
 
// Global Configuration Mode
 
```text
spanning-tree vlan [vlan-number] root primary: sets the STP priority to 24576, if another switch already has priority lower than 24576, sets the switch prirority to 4096
```

```text
spanning-tree vlan [vlan-number] priority 0: Always the root bridge
```

```text
spanning-tree vlan [vlan-number] root secondary
```
 
// Interface Configuration Mode  
spanning-tree \<vlan\> [vlan-number] cost [cost-number]: increase cost of interface on specific vlan
 
```text
spanning-tree portfast: enables portfast on all access ports
```

```text
default: for enabling globlally on global conf mode
```

```text
spanning-tree portfast disable: disable portfast on interface  
spanning-tree portfast trunk: enable portfast on trunk ports
```
 
```text
spanning-tree bpduguard enable: enable BPDU guard on all portfast-enabled interfaces
```

```text
default: for enabling globlally on global conf mode
```
 
```text
spanning-tree bpdufilter enable: Disables STP on the port (Doesn't send, ignores BPDUs)
```

```text
default: for enabling globlally on global conf mode (safer option)
```

```text
spanning-tree bpdufilter dsiable: Disable on specific ports
```
 
```text
spanning-tree linktype [options]: Configure link type on interfaces
```

```text
edge
```

```text
point-to-point / P2p by default
```

```text
shared / Shr by default connected to Hub
```
 
```text
// Root Guard, Loop Guard are mutually exclusive  
// More specific configuration takes effect
```
 
```text
spanning-tree guard root: enables Root guard on a port
```
 
```text
spanning-tree guard loop: enable loop guard on port
```

```text
default: for enabling globlally on global conf mode
```

```text
spanning-tree guard none: disable it on specific ports
```

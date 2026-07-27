## DTP (Dynamic Trunking Protocol)

Cisco proprietary protocol that allows Cisco switches to dynamically determine interface status without manual configuration

- Access Port or Trunk Port
- DTP should be disabled on all interfaces: security issues
- prefers ISL over 802.1q
 
## dynamic desirable mode interface forms trunk with

- access leads to mismatch in interfaces

```
switchport mode trunk / doesn't disable dtp
```

```
swtichport mode access / disables dtp
```

- ```
    switchport mode dynamic desirable
    ```
    
    ```
    Actively form trunk with other switches
    ```
    
- ```
    switchport mode dynamic auto / default administrative mode
    ```
    
    ```
    Does not try to actively form trunk with other switches
    ```
    
 
**static access**: access port that belongs to a single VLAN that doesn't change
 
```
switchport nonegotiate: disable DTP negotiation
```
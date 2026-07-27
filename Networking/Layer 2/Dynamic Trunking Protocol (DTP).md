---
type: concept
domain: networking
status: imported
aliases:
  - DTP
  - DTP (Dynamic Trunking Protocol)
---

# Dynamic Trunking Protocol (DTP)

Cisco proprietary protocol that allows Cisco switches to dynamically determine interface status without manual configuration

- Access Port or Trunk Port
- DTP should be disabled on all interfaces: security issues
- prefers ISL over 802.1q
 
## dynamic desirable mode interface forms trunk with

- access leads to mismatch in interfaces

```text
switchport mode trunk / doesn't disable dtp
```

```text
swtichport mode access / disables dtp
```

- ```text
    switchport mode dynamic desirable
    ```
    
    ```text
    Actively form trunk with other switches
    ```
    
- ```text
    switchport mode dynamic auto / default administrative mode
    ```
    
    ```text
    Does not try to actively form trunk with other switches
    ```
    
 
**static access**: access port that belongs to a single VLAN that doesn't change
 
```text
switchport nonegotiate: disable DTP negotiation
```

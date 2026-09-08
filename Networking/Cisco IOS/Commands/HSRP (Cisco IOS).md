---
type: command
domain: networking
status: reviewed
---

# HSRP (Cisco IOS)
## Verification
```text
# sh standby brief
```

## Group Settings
- `(config-if)# standby version 2`: select HSRP version 2
- `(config-if)# standby [<group-number>] ip [<ip-address>]`: configure the virtual IP address
- `(config-if)# standby [<group-number>] priority [<priority>]`: configure the priority
- `(config-if)# standby [<group-number>] preempt`: allow this router to take the active role
  when its priority is higher

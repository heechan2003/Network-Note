# Port Security

Allows control over which source MAC addresses are allowed to enter the switchport

- Action taken if unauthorized source MAC address enters the port
    - Default: place the interface in an 'err-disabled' state

![PC1 Port security only allow source MAC address A....](Exported%20image%2020260724141320-0.png)  

### Configuration

Can be Configured Manually ie. Maximum number of MAC addresses  
Default - First source MAC adress that enters the interface is allowed and configured

![Port security allowed MACs max 2 1 C.C.C manually ...](Exported%20image%2020260724141321-1.png)  

### Violation Modes

|   |   |
|---|---|
|Shutdown|Shutdown port by placing it in an err-disabled state￼Generates a Syslog and/or SNMP message when interface is disabled￼violation counter is set to 1|
|Restrict|Switch discards traffic from unauthorized MAC addresses￼Interface not disabled￼Syslog and/or SNMP message each time an auauthorized MAC is detected￼Violation counter incremented by 1 for each unathorized frame|
|Protect|Switch discards traffic from unauthorized MAC addresses￼Interface not disabled￼Does not generate Syslog and/or SNMP msg￼Does not increment violation counter|
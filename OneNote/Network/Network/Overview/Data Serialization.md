# Data Serialization

Process of Converting data into a standardized format/structure that can be stored or transmitted and reconstructed

![Data serialization languages allow us to represent...](Exported%20image%2020260724140704-0.png)  

## JSON (JavaScript Object Notation)

Open standard file format and data interchange format that use human-readable text to store and transmit data objects

- Derived from Java Script but is language-independent / whitespace insignificant
- Four primitive data types
    - String: Surrounded by double quotes
    - Number: Numeric value
    - Boolean: True or False
    - Null: null / intentional absence of any object value
- Two Structured Data types
    - Object: Unordered list of key-value pairs
        - Surrounded by curly brackets {}
        - key: string, value: any valid JSON data type
        - Each key pair seperated by commas / no comma after last pair
        - Nested Object

![key value object device name R1, vendor Cisco, Obj...](Exported%20image%2020260724140709-1.png)  

- Array: Series of values seperated by commas
    - No key-value pairs
    - Series of values separated by commas
 
## XML (Extensible Markup Language)

Developed as a markup languge (ie. HTML, are used to format text) / used as data serialization language

![? xml version1.0 encodingUTF8? ShowIpInterfaceBrie...](Exported%20image%2020260724140711-2.png)

- less Human-readable than JSON
- Whitespace insignificant
- used by REST APIs
- \<key\>value\<key\>
 
## YAML (YAML ain't Markup Language)

Used by network automation tool Ansible

![ip_interfaces Interface GigabitEthernet00 IPAddres...](Exported%20image%2020260724140713-3.png)

- Very human-readable
- Whitespace significant
- starts with --- / - is used to indicate a list
- key:value
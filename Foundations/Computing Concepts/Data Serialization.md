---
type: concept
domain: foundations
status: reviewed
---

# Data Serialization
The process of converting data into a defined representation that can be stored or transmitted and later reconstructed
![[Attachments/Foundations/Data Serialization/Exported image 20260724140704-0.png|Data serialization languages allow us to represent...]]

## JSON (JavaScript Object Notation)
An open text-based data-interchange format
- Derived from JavaScript syntax but language-independent
- Insignificant whitespace is allowed between tokens; whitespace inside strings is data

### Primitive data types
- String: Surrounded by double quotes
- Number: Numeric value
- Boolean: true or false
- Null: null / intentional absence of any object value

### Structured data types
**Object**
Unordered list of key-value pairs
- Surrounded by curly brackets {}
- key: string (double quoted), value: any valid JSON data type
- Each member is separated by a comma / standard JSON does not allow a trailing comma
- Nested Object
![[Attachments/Foundations/Data Serialization/Exported image 20260724140709-1.png|key value object device name R1, vendor Cisco, Obj...]]

**Array \ List**
Ordered series of values separated by commas
- Surrounded by \[]
- No key-value pairs
 
## XML (Extensible Markup Language)
An extensible markup language that can represent structured data

![[Attachments/Foundations/Data Serialization/Exported image 20260724140711-2.png|? xml version1.0 encodingUTF8? ShowIpInterfaceBrie...]]
- Often more verbose than JSON
- Whitespace between tags can be character data: whether an application treats it as significant depends on the document and processor
- Indentation is not a requirement (easier to read for humans)
- Can be used as a REST API representation
- `<key>value</key>`
 
## YAML (YAML Ain't Markup Language)
Used by network automation tool Ansible
- Superset of JSON: YAML parser understands JSON
- Very human-readable

![[Attachments/Foundations/Data Serialization/Exported image 20260724140713-3.png|ip_interfaces Interface GigabitEthernet00 IPAddres...]]
- Indentation is significant in block style (must use spaces not tabs)
- Indentation with spaces conveys block structure
- `---` can explicitly mark the start of a document but is optional for a single bare document
- `-` introduces an item in a block sequence
- Mapping entry: `key: value`

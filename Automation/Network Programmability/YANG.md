---
type: concept
domain: automation
status: draft
aliases:
  - Yet Another Next Generation
  - YANG Data Model
sources:
  - https://www.rfc-editor.org/rfc/rfc6020
  - https://www.rfc-editor.org/rfc/rfc7950
---

# YANG
Yet Another Next Generation: Data modeling language that defines the structure, types, and constraints of configuration and operational data on a network device
- Similar role to SNMP MIBs (Management Information Base)
	- MIBs mainly cover monitoring while YANG covers configuration, state, and operations together
- YANG 1.0: RFC 6020 / YANG 1.1 (current): RFC 7950
- YANG defines the structure of data not how it is encoded
	- encoded as XML over NETCONF, JSON or XML over RESTCONF
	- gRPC-based tools also use YANG models

**Data Model Scope**

| Scope                  | Role                               | YANG Statement          |
| ---------------------- | ---------------------------------- | ----------------------- |
| Configuration data     | Writable settings                  | `config true` (default) |
| Operational state data | Read-only current condition        | `config false`          |
| Operations             | Invoked actions (input and output) | `rpc`, `action`         |
| Notifications          | Events the device pushes           | `notification`          |

**Model Types**

| Model Type    | Maintained By                      | Scope                                 |
| ------------- | ---------------------------------- | ------------------------------------- |
| Standard      | IETF, IEEE                         | Industry-wide, vendor-neutral         |
| OpenConfig    | Network operators                  | Vendor-neutral, operator-driven       |
| Vendor native | Vendor, e.g. `Cisco-IOS-XE-native` | Vendor-specific products and features |
## Benefits
- Consistent data structure across vendors and platforms when standard models are used (reused across NETCONF, RESTCONF, and gRPC-based interfaces)
- Data is validated against the model's types and constraints before it is applied
- Structured data replaces screen-scraping CLI output
- Tools and code can be generated from models

## Model Structure
Hierarchical tree of nodes
- Module: unit that defines a data model / identified by a namespace URI and a short prefix
- Data types: built-in types such as `string`, `boolean`, `enumeration`, and `empty`, plus imported derived types such as `inet:ip-address`

**Node**

| Node Type | Holds                                      | XML Encoding                      | JSON Encoding         |
| --------- | ------------------------------------------ | --------------------------------- | --------------------- |
| container | Group of related nodes                     | Element containing child elements | Object                |
| list      | Multiple entries, each identified by a key | Element repeated once per entry   | Array of objects      |
| leaf      | Single value                               | Element containing a text value   | `"name": value` pair  |
| leaf-list | Multiple values of the same type           | Element repeated once per value   | Array of plain values |

**Tree Format**
pyang renders a module as a readable tree

Example: `Cisco-IOS-XE-arp` module for static ARP entries
```bash
pyang -f tree Cisco-IOS-XE-arp.yang
```

```console
module: Cisco-IOS-XE-arp
  augment /ios:native:
    +--rw arp
       +--rw arp-entry* [ip]
       |  +--rw ip                  inet:ip-address
       |  +--rw hardware-address?   string
       |  +--rw arp-type?           enumeration
       |  +--rw alias?              empty
       +--rw vrf* [vrf-name]
          +--rw vrf-name     string
          +--rw arp-entry* [ip]
             +--rw ip                  inet:ip-address
             +--rw hardware-address?   string
             +--rw arp-type?           enumeration
             +--rw alias?              empty
```

|Symbol|Meaning|
|---|---|
|`rw`|Configuration data (read-write)|
|`ro`|State data (read-only)|
|`*`|List or leaf-list|
|`[ip]`|List key|
|`?`|Optional node|

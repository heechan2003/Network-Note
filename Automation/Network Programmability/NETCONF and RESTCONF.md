---
type: concept
domain: automation
status: draft
aliases:
  - NETCONF
  - RESTCONF
  - Network Configuration Protocol
sources:
  - https://www.rfc-editor.org/rfc/rfc6241
  - https://ncclient.readthedocs.io/en/latest/manager.html
  - https://www.rfc-editor.org/rfc/rfc8040
  - https://www.cisco.com/c/en/us/support/docs/storage-networking/management/200933-YANG-NETCONF-Configuration-Validation.html
  - https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/prog/configuration/1612/b_1612_programmability_cg/restconf_programmable_interface.html
commands:
  - "[[Networking/Cisco IOS/Commands/NETCONF and RESTCONF (Cisco IOS)|NETCONF and RESTCONF (Cisco IOS)]]"
---

# NETCONF and RESTCONF
Model-driven management protocols that read and change device data structured by YANG models

## NETCONF
Protocol developed by IETF to install, manipulate and delete the configuration of network devices
- Session-based: one session carries the `<hello>` exchange and multiple RPCs
- Runs over SSH/TCP
- XML for data encoding / Remote Procedure Call (RPC) for messages
- RFC 6241

### Protocol Layers
![[NETCONF and RESTCONF-img-20260929-172840.png]]

| Layer      | Role                                                      | Elements                                 |
| ---------- | --------------------------------------------------------- | ---------------------------------------- |
| Content    | Configuration and operational data defined by YANG models | `<data>`                                 |
| Operations | Actions on the data                                       | `<get>`, `<get-config>`, `<edit-config>` |
| Messages   | Remote procedure call framing                             | `<rpc>`, `<rpc-reply>`                   |
| Transport  | Secure session between client and server                  | SSH, TCP port 830 by default             |

**Session Establishment**
Client and server each send `<hello>` listing their capabilities, such as supported YANG models and optional datastores
- No operation can run until the capability exchange completes
- Manual session: `-s` requests the `netconf` SSH subsystem / device answers with its `<hello>`
```console
user@client$ ssh -s admin@192.0.2.10 -p 830 netconf
```

**RPC Replies**
Each `<rpc>` carries a `message-id` / the matching `<rpc-reply>` returns the same ID
- `<ok/>`: operation succeeded
- `<data>`: retrieved data
- Empty `<data/>`: request accepted but nothing matched
- `<rpc-error>`: operation failed

### Datastores
Complete copy of device's configurations

| Datastore   | Role                                                                                         |
| ----------- | -------------------------------------------------------------------------------------------- |
| `running`   | Active configuration / always present                                                        |
| `candidate` | Scratch copy edited safely / changes take effect only after `<commit>` / optional capability |
| `startup`   | Configuration loaded at boot / optional capability                                           |
- `<lock>` and `<unlock>` prevent other clients from changing a datastore during an edit
- `<commit>` copies `candidate` into `running`
- On IOS XE, the candidate datastore is disabled by default and must be enabled explicitly
- IOS XE: save with the `<cisco-ia:save-config/>` RPC from the `cisco-ia` YANG module
	- `<edit-config>` to `running` is not saved to startup automatically

```xml
<rpc xmlns="urn:ietf:params:xml:ns:netconf:base:1.0" message-id="101">
  <cisco-ia:save-config xmlns:cisco-ia="http://cisco.com/yang/cisco-ia"/>
</rpc>
```

### Operations
| Operation         | Description                                                                                                       |
| ----------------- | ----------------------------------------------------------------------------------------------------------------- |
| `<get>`           | Retrieve running configuration and device state information                                                       |
| `<get-config>`    | Retrieve all or part of a specified configuration datastore                                                       |
| `<edit-config>`   | Load all or part of a specified configuration to the target configuration datastore                               |
| `<copy-config>`   | Create or replace an entire configuration datastore with the contents of another complete configuration datastore |
| `<delete-config>` | Delete a configuration datastore / the `<running>` datastore cannot be deleted                                    |
| `<commit>`        | Implement the configuration data contained in the candidate configuration                                         |
| `<lock>`          | Lock one specified configuration datastore against changes by other sessions                                      |
| `<unlock>`        | Release a configuration lock previously obtained with `<lock>`                                                    |
| `<close-session>` | Request graceful termination of a NETCONF session                                                                 |
| `<kill-session>`  | Force the termination of a NETCONF session                                                                        |

**Edit-Config Operation Attribute**
Set on an element inside `<edit-config>` to control how that element changes the target datastore

|Operation|Effect|
|---|---|
|`merge`|Merges the element into the existing configuration / default|
|`replace`|Replaces the existing configuration at that level|
|`create`|Adds the element only if it does not exist / error if it already exists|
|`delete`|Deletes the element / error if it does not exist|
|`remove`|Deletes the element if it exists / no error if it does not|
```xml
<interface xmlns:nc="urn:ietf:params:xml:ns:netconf:base:1.0" nc:operation="delete">
  <name>Loopback100</name>
</interface>
```

### Configuration Workflow
Example: create Loopback100 on an IOS XE router with ncclient (Python NETCONF client library)

**Enable NETCONF on the Device**
Prerequisites and `netconf-yang`: [[Networking/Cisco IOS/Commands/NETCONF and RESTCONF (Cisco IOS)#NETCONF|NETCONF commands]]

**Python Script**
```python
from ncclient import manager

LOOPBACK_CONFIG = """
<config>
  <interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces">
    <interface>
      <name>Loopback100</name>
      <description>Configured by NETCONF</description>
      <type xmlns:ianaift="urn:ietf:params:xml:ns:yang:iana-if-type">ianaift:softwareLoopback</type>
      <enabled>true</enabled>
      <ipv4 xmlns="urn:ietf:params:xml:ns:yang:ietf-ip">
        <address>
          <ip>10.100.100.1</ip>
          <netmask>255.255.255.255</netmask>
        </address>
      </ipv4>
    </interface>
  </interfaces>
</config>
"""

LOOPBACK_FILTER = """
<interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces">
  <interface>
    <name>Loopback100</name>
  </interface>
</interfaces>
"""

with manager.connect(host="192.0.2.10", port=830, username="admin",
                     password="cisco", hostkey_verify=False) as m:
    reply = m.edit_config(target="running", config=LOOPBACK_CONFIG)
    print(reply.ok)

    reply = m.get_config(source="running", filter=("subtree", LOOPBACK_FILTER))
    print(reply.data_xml)
```

| Script Element                                          | Meaning                                                                                                                             |
| ------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------- |
| `manager.connect(...)`                                  | Opens SSH to TCP port 830 and performs the `<hello>` capability exchange / `m.server_capabilities` lists what the device advertised |
| `hostkey_verify=False`                                  | Skips SSH host key verification / lab use only                                                                                      |
| `LOOPBACK_CONFIG`                                       | Payload shaped by the `ietf-interfaces` model, with `ietf-ip` adding IPv4 / each `xmlns` identifies a YANG module                   |
| `edit_config(target="running")`                         | Sends `<edit-config>` / ncclient defaults to `candidate`, so `running` must be named when the candidate datastore is disabled       |
| `reply.ok`                                              | `True` when the reply contains `<ok/>`                                                                                              |
| `get_config(source="running", filter=("subtree", ...))` | Sends `<get-config>` with a subtree filter that returns only the matching part of the configuration                                 |
| `reply.data_xml`                                        | Contents of `<data>` as an XML string                                                                                               |

**Candidate Datastore Variant**
When the [[Networking/Cisco IOS/Commands/NETCONF and RESTCONF (Cisco IOS)#Candidate Datastore|candidate datastore]] is enabled, lock it, edit it, and commit inside the same session
```python
    with m.locked(target="candidate"):
        m.edit_config(target="candidate", config=LOOPBACK_CONFIG)
        m.commit()
```

**RPC Exchange**
Illustrative `<get-config>` request and reply
- ncclient generates UUID-based message IDs rather than `101`
```xml
<rpc message-id="101" xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
  <get-config>
    <source>
      <running/>
    </source>
    <filter type="subtree">
      <interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces">
        <interface>
          <name>Loopback100</name>
        </interface>
      </interfaces>
    </filter>
  </get-config>
</rpc>
```

```xml
<rpc-reply message-id="101" xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
  <data>
    <interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces">
      <interface>
        <name>Loopback100</name>
        <description>Configured by NETCONF</description>
        <type xmlns:ianaift="urn:ietf:params:xml:ns:yang:iana-if-type">ianaift:softwareLoopback</type>
        <enabled>true</enabled>
        <ipv4 xmlns="urn:ietf:params:xml:ns:yang:ietf-ip">
          <address>
            <ip>10.100.100.1</ip>
            <netmask>255.255.255.255</netmask>
          </address>
        </ipv4>
      </interface>
    </interfaces>
  </data>
</rpc-reply>
```

## RESTCONF
Maps YANG specification to RESTful interface and uses HTTPS for transport
- Newer and lighter than NETCONF / Not a replacement
- No transactions: no candidate datastore, `<lock>`, or `<commit>` / each request is applied to the running configuration on its own
- Stateless: each HTTP request stands alone
- RFC 8040

### Protocol Layers
No separate message layer: each HTTP request and response carries one operation
![[NETCONF and RESTCONF-img-20260929-210446.png]]

| Layer      | Role                                                      | Elements                       |
| ---------- | --------------------------------------------------------- | ------------------------------ |
| Content    | Configuration and operational data defined by YANG models | XML or JSON                    |
| Operations | Actions on the data                                       | GET, POST, PUT, PATCH, DELETE  |
| Transport  | Secure session between client and server                  | HTTPS, TCP port 443 by default |

### URI Structure
```text
https://<address>/<root>/data/<yang-module>:<container>/<leaf>[?<options>]
```

| URI Part                    | Meaning                                                                                                                                                            |
| --------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `<address>`                 | Hostname or IP address of the RESTCONF agent (network device)                                                                                                      |
| `<root>`                    | Main entry point for RESTCONF requests, normally `/restconf` / discoverable with `GET /.well-known/host-meta`                                                      |
| `data`                      | RESTCONF API resource type for data                                                                                                                                |
| `<yang-module>:<container>` | Base YANG container qualified by its module, e.g. `ietf-interfaces:interfaces` or `Cisco-IOS-XE-native:native` / optional: `/restconf/data` alone returns all data |
| `<leaf>`                    | Single value / always the last segment when present                                                                                                                |
| `<list>=<key>`              | Selects one list entry by key, e.g. `interface=Loopback100` / the path can continue below it / multiple keys are comma-separated                                   |
| `?<options>`                | Optional parameters that change the returned results, e.g. `?depth=1` or `?fields=name`                                                                            |
- Path segments follow the YANG Tree
- Reserved characters in key values are percent-encoded
	- e.g. `GigabitEthernet1/0/1` = `GigabitEthernet1%2F0%2F1`

Example: `https://192.0.2.10/restconf/data/ietf-interfaces:interfaces/interface=Loopback100`

### Operations
| HTTP Method | Operation                            | NETCONF Equivalent                                |
| ----------- | ------------------------------------ | ------------------------------------------------- |
| GET         | Read data                            | `<get-config>`, `<get>`                           |
| HEAD        | Read headers only                    | `<get-config>`, `<get>`                           |
| POST        | Create a resource or invoke an RPC   | `<edit-config>` create                            |
| PUT         | Create or replace a resource         | `<copy-config>` or `<edit-config>` create/replace |
| PATCH       | Merge into an existing resource      | `<edit-config>` merge                             |
| DELETE      | Delete a resource                    | `<edit-config>` delete                            |
| OPTIONS     | List the methods a resource supports | None                                              |

### RESTCONF HTTP Messages
Header and media type definitions: [[Networking/Application/Hypertext Transfer Protocol (HTTP)#Headers|HTTP headers]]

**Request Headers**
- `Accept` and `Content-Type` use `application/yang-data+json` or `application/yang-data+xml`
	- data follows YANG encoding rules such as module-qualified names, not plain JSON or XML
- `Accept` is optional: server uses its default format without it
	- IOS XE returns XML by default
- `Content-Type` is required when the request has a body (POST, PUT, PATCH)
- `Authorization`: [[Automation/Network Programmability/REST API#Basic Authentication|Basic authentication]] with a privilege 15 user
	- missing or invalid credentials return 401

**Response Headers**
- `Location`: returned after a POST creates a resource (201 Created)

**Status Codes**
Code meanings: [[Networking/Application/Hypertext Transfer Protocol (HTTP)#HTTP Response|HTTP status codes]]

|Method|Success|Common Errors|
|---|---|---|
|GET|200 OK|404 resource does not exist|
|POST|201 Created|409 resource already exists|
|PUT|201 Created if new / 204 No Content if replaced|400 invalid payload|
|PATCH|204 No Content or 200 OK|404 resource does not exist / 400 invalid payload|
|DELETE|204 No Content|404 resource does not exist|
- 401 Unauthorized or 403 Forbidden can follow any method / servers may return 404 instead to avoid revealing that a resource exists

**Error Payload**
4xx and 5xx responses carry `ietf-restconf:errors` body with one or more `error` entries

| Field           | Meaning                                                                                                                |
| --------------- | ---------------------------------------------------------------------------------------------------------------------- |
| `error-type`    | Layer where the error occurred: `transport`, `rpc`, `protocol`, or `application`                                       |
| `error-tag`     | Fixed error identifier that maps to the HTTP status / e.g. `invalid-value` 400, `access-denied` 403, `data-exists` 409 |
| `error-path`    | Node in the request that caused the error / optional                                                                   |
| `error-message` | Human-readable description / optional                                                                                  |

**JSON Payload**
Top-level member names are qualified by YANG module
- e.g. `{"Cisco-IOS-XE-native:severity": "informational"}`

### Configuration Workflow
Example: create the same Loopback100 with requests (Python HTTP library)

**Enable RESTCONF on the Device**
Prerequisites and `restconf`: [[Networking/Cisco IOS/Commands/NETCONF and RESTCONF (Cisco IOS)#RESTCONF|RESTCONF commands]]

**Python Script**
```python
import requests

URL = "https://192.0.2.10/restconf/data/ietf-interfaces:interfaces/interface=Loopback100"
HEADERS = {
    "Accept": "application/yang-data+json",
    "Content-Type": "application/yang-data+json",
}
AUTH = ("admin", "cisco")

payload = {
    "ietf-interfaces:interface": [
        {
            "name": "Loopback100",
            "description": "Configured by RESTCONF",
            "type": "iana-if-type:softwareLoopback",
            "enabled": True,
            "ietf-ip:ipv4": {
                "address": [
                    {"ip": "10.100.100.1", "netmask": "255.255.255.255"}
                ]
            },
        }
    ]
}

response = requests.put(URL, headers=HEADERS, auth=AUTH, json=payload, verify=False)
print(response.status_code)

response = requests.get(URL, headers=HEADERS, auth=AUTH, verify=False)
print(response.status_code)
print(response.json())
```

| Script Element                    | Meaning                                                                                                                                                                       |
| --------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `URL`                             | Data resource URI selecting the Loopback100 list entry                                                                                                                        |
| `HEADERS`                         | Media types for the request body and the response                                                                                                                             |
| `AUTH`                            | HTTP Basic credentials for a privilege 15 user                                                                                                                                |
| `payload`                         | Python dict shaped by `ietf-interfaces`, with `ietf-ip` adding IPv4 / keys are module-qualified / the list entry is a one-element list / Python `True` is sent as JSON `true` |
| `requests.put(..., json=payload)` | Creates or replaces Loopback100 / 201 Created if new, 204 No Content if replaced                                                                                              |
| `verify=False`                    | Skips TLS certificate validation for the device's self-signed certificate / lab use only                                                                                      |
| `response.json()`                 | Parses the JSON response body into a Python dict                                                                                                                              |

**HTTP Exchange**
Illustrative PUT request headers and response status / the request body is `payload` encoded as JSON
```http
PUT /restconf/data/ietf-interfaces:interfaces/interface=Loopback100 HTTP/1.1
Host: 192.0.2.10
Accept: application/yang-data+json
Content-Type: application/yang-data+json
Authorization: Basic YWRtaW46Y2lzY28=

HTTP/1.1 201 Created
```

Illustrative GET response body
```json
{
  "ietf-interfaces:interface": [
    {
      "name": "Loopback100",
      "description": "Configured by RESTCONF",
      "type": "iana-if-type:softwareLoopback",
      "enabled": true,
      "ietf-ip:ipv4": {
        "address": [
          {"ip": "10.100.100.1", "netmask": "255.255.255.255"}
        ]
      }
    }
  ]
}
```

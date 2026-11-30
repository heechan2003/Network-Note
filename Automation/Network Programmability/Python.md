---
type: concept
domain: automation
status: draft
aliases:
  - Python Scripting
sources:
  - https://docs.python.org/3/tutorial/index.html
  - https://docs.python.org/3/library/json.html
  - https://requests.readthedocs.io/en/latest/user/quickstart/
  - https://requests.readthedocs.io/en/latest/user/authentication/
  - https://requests.readthedocs.io/en/latest/user/advanced/
---

# Python
high-level, general-purpose programming language known for readable code, simple syntax, and a large standard library

## Script Components
| Component         | Looks like                                | Meaning                                                                          |
| ----------------- | ----------------------------------------- | -------------------------------------------------------------------------------- |
| Shebang           | `#!/usr/bin/env python3`                  | Tells Unix shell to run the file with Python 3                                   |
| Comment           | `# text`                                  | Ignored                                                                          |
| Multi-line string | `"""text"""`                              | String spanning several lines                                                    |
| Variable          | `host = "192.0.2.20"`                     | `=` assigns a value / `==` compares two values                                   |
| Import            | `import requests`                         | Loads a module (library) so the script can use its functions                     |
| From import       | `from requests.auth import HTTPBasicAuth` | Loads one name from a module                                                     |
| Function          | `def get_token(host):`                    | Reusable block that runs only when called                                        |
| Built-in function | `print(x)`                                | Part of Python itself / needs no import                                          |
| Conditional       | `if code == 200:` / `elif` / `else:`      | Runs a block only when its condition is true                                     |
| Loop              | `for device in devices:`                  | Runs a block once per item in a list                                             |
| Indentation       | 4 spaces                                  | Marks which lines belong to a block                                              |
| String formatting | `f"https://{host}/api"`                   | Inserts a variable into a string / `"https://{}/api".format(host)` does the same |

## Data Types
Python types map one-to-one to [[Foundations/Computing Concepts/Data Serialization#JSON (JavaScript Object Notation)|JSON]] types
- Python capitalizes `True` / `False` / `None` and allows single quotes
- JSON uses lowercase `true` / `false` / `null` and double quotes only


| Python type     | Example                           | JSON type        |
| --------------- | --------------------------------- | ---------------- |
| `str`           | `"R1"`                            | string           |
| `int` / `float` | `443` / `1.5`                     | number           |
| `bool`          | `True` / `False`                  | `true` / `false` |
| `None`          | `None`                            | `null`           |
| `list`          | `["R1", "R2"]`                    | array            |
| `dict`          | `{"hostname": "R1", "port": 443}` | object           |

## JSON Module
Converts between JSON text and Python objects
- `json.loads(text)`: JSON string → Python dict or list
- `json.dumps(obj, indent=4)`: Python object → JSON string
- The `s` means string: `json.load()` and `json.dump()` read and write files instead

## REST API Calls
The `requests` module sends HTTP requests, one function per method: `requests.get()`, `post()`, `put()`, `patch()`, `delete()`
Example: list the devices in the [[Networking/Operations/Cisco Catalyst Center#Northbound API|Catalyst Center API]] inventory

```python
import requests
from requests.auth import HTTPBasicAuth

HOST = "192.0.2.20"

def get_token(username, password):
    url = f"https://{HOST}/dna/system/api/v1/auth/token"
    response = requests.post(url, auth=HTTPBasicAuth(username, password), verify=False)
    return response.json()["Token"]

token = get_token("admin", "Cisco123!")
headers = {"X-Auth-Token": token}
url = f"https://{HOST}/dna/intent/api/v1/network-device"
response = requests.get(url, headers=headers, verify=False)

if response.status_code == 200:
    for device in response.json()["response"]:
        print(device["hostname"], device["managementIpAddress"])
else:
    print("Request failed:", response.status_code)
```

| Script element                           | Meaning                                                                   |
| ---------------------------------------- | ------------------------------------------------------------------------- |
| `auth=HTTPBasicAuth(username, password)` | Sends the credentials as HTTP Basic authentication to get a token         |
| `response.json()["Token"]`               | Parses the JSON body into a dict and returns the value under `"Token"`    |
| `headers = {"X-Auth-Token": token}`      | Dict of HTTP headers / carries the token on every later request           |
| `verify=False`                           | Skips TLS certificate validation for a self-signed certificate / lab only |
| `response.status_code`                   | HTTP status code as an `int`                                              |
| `response.json()["response"]`            | Device list stored under the `"response"` key                             |

- `auth=("admin", "cisco")`: tuple shorthand for `HTTPBasicAuth`
- `json=payload`: encodes a dict as the JSON request body and sets `Content-Type: application/json`
- RESTCONF scripts use the same `requests` pattern with YANG-JSON media types, and NETCONF scripts use the `ncclient` library: [[Automation/Network Programmability/NETCONF and RESTCONF|NETCONF and RESTCONF]]

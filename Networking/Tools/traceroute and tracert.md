---
type: command
domain: networking
status: reviewed
aliases:
  - traceroute - tracert
  - tracert
---

# traceroute and tracert

`traceroute` (Unix-like systems) and `tracert` (Windows) elicit responses from
successive hop limits to estimate a path. Load balancing, filtering, return-path
differences, and routing changes can make the displayed path incomplete or
non-unique.
 
## Syntax:

```text
tracert [options] destination
traceroute [options] destination
```
 
## Options:

```text
Windows tracert:
-d: do not resolve addresses to hostnames
-h <max_hops>: maximum number of hops
-w <timeout_ms>: timeout for each reply in milliseconds

Typical Unix traceroute:
-n: do not resolve addresses to hostnames
-m <max_hops>: maximum number of hops
-w <seconds>: wait time for a probe reply
```

Unix options vary by implementation.
 
## Examples:

```text
tracert -d google.com
```

```text
tracert -h 15 8.8.8.8
```
 
## Notes:

- A missing reply at hop 3 does not prove a failure between hops 2 and 3. A
  router can forward transit traffic while filtering or rate-limiting the
  control-plane response.
- An asterisk means no matching reply arrived before the timeout. Later hops
  may still respond.

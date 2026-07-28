---
type: concept
domain: automation
status: imported
aliases:
  - Tools
---

# Tool Design for AI Agents

## Designing Tools
 
### Good Tool

- Narrow: Performs one understandable operation
- Well-described: The model knows when it is appropriate
- Structured: Inputs and outputs follow defined schemas
- Validated: Illegal arguments are rejected by code
- Least-privileged: It has only the access it needs
- Observable: Calls and results are recorded
- Bounded: Time, output size, and resource use have limits
 
### Actions

**Read-Only Tools:** Inspect state  
**Reversible write tools:** Make changes that can be undone
**Irreversible or high-impact tools:** May delete, isolate, publish, purchase, or disrupt
 
### Idempotency

An idempotent action can be repeated without changing the result beyond the effect of the first successful application.

- Reading status or setting a resource to a specified desired state can be idempotent. Sending another email or incrementing a counter is not.

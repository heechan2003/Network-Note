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

- Narrow: Performs one understandble operation
- Well described: The model know when it is appropriate
- Structured: Inputs and outputs follow defined schemas
- Validated: Illegal arguments are rejected by code
- Least-privilged: It has only the access it needs
- Observable: Calls and results are recorded
- Bounded: time, output size, resources have lmits
 
### Actions

**Read-Only Tools:** Inspect state  
**Reversible Write tools:** Make changes that can be undone  
**Irreversible High impact tools:** May delete, isolat, publish, purchase, or disrupt
 
### Idempotency

Idempotent action can besafely repeated without creating additional effect

- Reading a status is idempotent, sending email/deleting is not

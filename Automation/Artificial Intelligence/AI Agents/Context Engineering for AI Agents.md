---
type: concept
domain: automation
status: reviewed
aliases:
  - Context
---

# Context Engineering for AI Agents

## Context Engineering

Building the information supplied to a model for a particular request.

- The model only knows what is present in its current input plus patterns learned during training
- Prompt engineering focuses on how instructions are written. Context engineering is broader: it decides which instructions, evidence, tools, state, and history to include.
 
### Model Request

1. System instructions and safety boundaries
2. The current goal
3. The triggering event
4. Available tool definitions
5. Relevant background information
6. Results from earlier tool calls
7. Required output format
 
### Good Context

If important evidence is missing, the model may guess. If irrelevant information is included, the model may overlook useful parts. If old instructions conflict with new ones, behavior may be inconsistent.

- Relevant to current decision
- Clearly separated by source and purpose
- Compact enough for the model
- Explicit about what is observed vs inferred
- Treated as untrusted when it came from outside the system
 
### Context Window

Every model has a finite context window: the amount of input and generated output it can process in one request. Long tool results may need filtering, summarization, or structured extraction.

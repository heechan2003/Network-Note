---
type: concept
domain: automation
status: imported
aliases:
  - Context
---

# Context Engineering for AI Agents

## Context Engineering

Bulding the input

- The model only knows what is present in its current input plus patterns learned during training
- Prompt engineering: On how instructions are written. Context engineering is broader: decides which instructions, evidence, tools, state and history
 
### Model Request

1. System instructions and safety boundaries
2. The current goal
3. The triggering event
4. Available tool definitions
5. Relevant background information
6. Result from earlier tool calls
7. Required output format
 
### Good Context

If important evidence is missing, the model may guess. If irrelevant information is included, model overlook useful parts. If old instruction conflict with new, behavior may be inconsistent.

- Relevant to current decision
- Clearly separated by source and purpose
- Compact enough for model
- Explicit about what is observed vs inferred
- Treated as untrusted when it came from outside the system
 
### Context Window

Every model has limited context window, amount of input, generated output it can process one request. Long tool may need filtering summarization, or structured extraction.

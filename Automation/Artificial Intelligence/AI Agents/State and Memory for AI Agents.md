---
type: concept
domain: automation
status: imported
aliases:
  - State and Memory
---

# State and Memory for AI Agents

## Working State

Information needed during one run.

- Current objective, completed tool calls, collected evidence, remaining step budget, current workflow state
 
## Memory

Long-term memory can introduce stale information, privacy risks, and accidental cross-task contamination.

- Memory is optional. A short-lived, event-driven agent may work best with fresh state for every alert.
 
### Conversation history

Earlier messages can help continuity, but blindly including them can introduce irrelevant or conflicting context.
 
### Episodic Memory

Records of earlier tasks or incidents, such as a prior investigation and its outcome.
 
### Semantic Memory

Stored facts or knowledge, often retrieved by semantic similarity, such as an asset inventory or network policy.
 
### Procedural Knowledge

Instructions describing how a task should be performed. These often belong in code, policies, prompts, or version-controlled playbooks rather than free-form memory.

---
type: concept
domain: automation
status: imported
aliases:
  - State and Memory
---

# State and Memory for AI Agents

## Working State

Information neede during one run

- Current objective, completed tool calls, collected evidence, remaining step budget, current workflow state
 
## Memory

Introduce stale information, privacy risks, accidental cross-task contamination

- Optional for agents, short lived event driven agent may work best with fresh state for every alert
 
### Conversation history

Earlier messages helping with continuity, blindly supporting these memories can introduce irrelevant context
 
### Episodic Memory

Records of earlier tasks, incidents. A prior investigation and outcomes
 
### Semantic Memory

Stored facts, knowldge often retrieved by menaing. Asset inventory, network policy
 
### Procedural Knowledge

Instructions describing how a task should be performed. These often belong in code, policies, prompts, or version controlled playbooks rather than free-form memory

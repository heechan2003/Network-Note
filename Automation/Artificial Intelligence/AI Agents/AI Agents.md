---
type: concept
domain: automation
status: reviewed
---

# AI Agents

An AI agent is a system that can:

1. Observe an environment (network, computer, database, web app...)
2. Interpret the observation in relation to the goal
3. Choose an action
4. Perform that action through an allowed tool
5. Inspect the result
6. Continue until it reaches a stopping condition
 ![[Attachments/Automation/AI Agents/Exported image 20260724101809-0.png|Goal and instructions V Environment Observe Decide...]]

## Core Model

### Environment

Part of the world the agent observes and affects
 
### Goal

Describes what successful behavior looks like. A useful goal is specific and has a clear completion condition.
 
### Observation

Information made available to the agent.

- Alert, user request, command output, sensor reading, database result...
- Not automatically trustworthy, may be incomplete, stale, malformed, malicious
 
### Decision Policy

Determines the next action from the current goal and observations.

- In an LLM-based agent, the model performs part of this role under instructions and tool definitions.
- The surrounding controller can limit tools and steps, validate arguments, and require approval.
 
### Actions and Tools

An action is something the agent asks surrounding software to do; a tool is a controlled interface that performs it.

- Query a database, retrieve a document, inspect a router, capture packets, or send a message
 
### State and Memory

State is information retained as the task progresses

- Original alert, tools already called, tool results, and a retry count
- State may be preserved for later tasks, but not all agents need long-term memory.
 
### Feedback and Stopping Conditions

Feedback is the result of an action and lets the system adjust its next decision.
Stopping conditions

- Report created, goal satisfied, maximum step count reached, time limit expires...
 
## Main Components

![[Attachments/Automation/AI Agents/Exported image 20260724101812-1.png|Trigger V Controller Model proposes a tool call or...]]

### Trigger

The event that starts the agent

- User request, alarm, schedule, webhook, or file change
 
### Controller or Orchestrator

Ordinary software that owns the loop / Agent's operational backbone

- Sends context to the model, validates responses, invokes tools, records state, handles failures, and decides when the process is over
 
### Model

The model interprets natural language and evidence and proposes the next useful response or action.

- Different models vary in reasoning quality, speed, cost, context capacity, tool-use ability, and hardware requirements
 
### Instructions

Instructions define role, goal, boundaries, output format and expected behavior

- System prompts, policy prompts, and task-specific prompts
 
### Tool Registry

Lists the actions the model may request

- Each tool should have a clear name, purpose, input schema, output shape, and permission level.
 
### Context Builder

Selects the information the model receives: instructions, current task, observations, relevant history, tool definitions and results
 
### State Store

Tracks current run

- In-memory object, JSON file, database row, or durable event log
 
### Guardrails and Policy Checks

Enforceable rules outside the model

- Restrict tool access, arguments, and resource usage
 
### Observability

Logs, traces, metrics, and appropriately protected inputs and outputs make an agent more understandable and testable.

- Without adequate telemetry, diagnosing failures becomes guesswork.
 
## Autonomy

Agent does not need unlimited freedom

|   |   |
|---|---|
|Fixed Automation|Every step is programmed|
|Model-assisted workflow|The model interprets or summarizes inside fixed steps|
|Tool-Selecting agent|The model chooses among approved tools|
|Planning agent|The model creates and adjusts a multi-step plan|
|High-autonomy agent|The model can pursue broad goals and perform impactful actions|
 
More autonomy is not automatically better. It increases the number of possible behaviors, which makes testing, security, cost control, and failure recovery harder.

Prefer the lowest autonomy level that reliably accomplishes the task.

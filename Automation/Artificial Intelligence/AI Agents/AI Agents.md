---
type: concept
domain: automation
status: imported
---

# AI Agents

System that can

1. Observe an environment (network, computer, database, web app...)
2. Interpret the observation in relation to the goal
3. Choose an action
4. Perform that action through allowed tool
5. Inspect the result
6. Continue until it reaches a stopping condition
 ![[Attachments/Automation/AI Agents/Exported image 20260724101809-0.png|Goal and instructions V Environment Observe Decide...]]

## Core Model

### Environment

Part of the world the agent observes and affects
 
### Goal

### Says what successful behavior looks like. A useful goal is specific
 
### Observation

### Information made available to the agent.

- Alert, user request, command output, sensor reading, database result...
- Not automatically trustworthy, may be incomplete, stale, malformed, malicious
 
### Decision Policy

Determines the next action from current goal and observaiton.

- LLM Agent: plays part of this role, guided by instructions and tool definitions
- how many tools, steps, which arguments are valid, when approval is required
 
### Actions and Tools

An action is something the agent ask surrounding software to do, a tool is controlled interface that performs it

- Query databse, retrieve document, inspect router, capture packets, send message...
 
### State and Memory

State is information retained as the task progresses

- Original alert, tool already called, tool results, a retry count...
- State preserved for later tasks, not all agents need long-term memory
 
### Feedback and Stopping Conditions

Feedback is result of an action, lets system adjust the next decision  
Stopping conditions

- Report created, goal satisfied, maximum step count reached, time limit expires...
 
## Main Component

![[Attachments/Automation/AI Agents/Exported image 20260724101812-1.png|Trigger V Controller Model proposes a tool call or...]]

### Trigger

The event that starts the agent

- User request, alarm, schedule, webhook, file change,...
 
### Controller or Orchestrator

Ordinary software that owns the loop / Agent's operational backbone

- Sends context to the model, validates response, invoke tools, records state, handles failuers, decides when process is over
 
### Model

The model interprets languages/evidence and proposes the next useful response.

- Different models vary in reasoning quality, speed, cost, context capacity, tool-use ability, and hardware requirements
 
### Instructions

Instructions define role, goal, boundaries, output format and expected behavior

- System prompts, policy prompt, agent prompt
 
### Tool Registry

Lists the actions the model may request

- Each tool should have clear name, purpose, input schema, output shape, and permission level
 
### Context Builder

Selects the information the model receives: instructions, current task, observations, relevant history, tool definitions and results
 
### State Store

Tracks current run

- In-memory object, JSON file, databse row, durable event log
 
### Guardrails and Policy Checks

Enforcable rules outside the model

- Restrict tool access, arguments, resource usage..
 
### Observability

Logs, traces, metrics and saved inputs/outputs make agent understandble and testable

- Failures become guesswork without
 
## Autonomy

Agent does not need unlimited freedom

|   |   |
|---|---|
|Fixed Automation|Every step is programmed|
|Model assisted workflow|The model interprets or summarizes inside fixed steps|
|Tool-Selecting agent|The model chooses among approved tools|
|Planning agent|The model creates and adjusts a multi-step plan|
|High-autonomy agent|The model can pursue broad goals and perform impactful actions|
 
More autonomy is not automatically better. It increases the number of possible behaviors, which makes testing, security, cost control, and failure recovery harder.  
Best desgin: Lowest autonomy level that accomplishes the task
